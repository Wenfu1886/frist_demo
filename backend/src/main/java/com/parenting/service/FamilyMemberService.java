package com.parenting.service;

import com.baomidou.mybatisplus.core.conditions.query.LambdaQueryWrapper;
import com.baomidou.mybatisplus.extension.service.impl.ServiceImpl;
import com.parenting.entity.Baby;
import com.parenting.entity.FamilyMember;
import com.parenting.entity.FamilyRequest;
import com.parenting.entity.User;
import com.parenting.exception.BusinessException;
import com.parenting.mapper.BabyMapper;
import com.parenting.mapper.FamilyMemberMapper;
import com.parenting.mapper.FamilyRequestMapper;
import com.parenting.mapper.UserMapper;
import lombok.RequiredArgsConstructor;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.util.ArrayList;
import java.util.HashSet;
import java.util.List;
import java.util.Set;

@Service
@RequiredArgsConstructor
public class FamilyMemberService extends ServiceImpl<FamilyMemberMapper, FamilyMember> {

    private final FamilyMemberMapper familyMemberMapper;
    private final FamilyRequestMapper familyRequestMapper;
    private final BabyMapper babyMapper;
    private final UserMapper userMapper;

    public List<Long> getFamilyUserIds(Long userId) {
        // 获取用户所在的所有家庭（只包含已批准的）
        LambdaQueryWrapper<FamilyMember> wrapper = new LambdaQueryWrapper<>();
        wrapper.eq(FamilyMember::getUserId, userId)
               .eq(FamilyMember::getDeleted, 0)
               .eq(FamilyMember::getStatus, "approved");
        List<FamilyMember> memberships = familyMemberMapper.selectList(wrapper);

        if (memberships.isEmpty()) {
            // 如果用户没有家庭成员记录，返回自己的ID
            List<Long> ownId = new ArrayList<>();
            ownId.add(userId);
            return ownId;
        }

        // 获取所有家庭ID
        List<Long> familyIds = memberships.stream()
                .map(FamilyMember::getFamilyId)
                .toList();

        // 获取已批准的家庭成员
        LambdaQueryWrapper<FamilyMember> memberWrapper = new LambdaQueryWrapper<>();
        memberWrapper.in(FamilyMember::getFamilyId, familyIds)
                    .eq(FamilyMember::getDeleted, 0)
                    .eq(FamilyMember::getStatus, "approved");
        List<FamilyMember> allMembers = familyMemberMapper.selectList(memberWrapper);

        // 获取家庭成员ID
        List<Long> memberUserIds = allMembers.stream()
                .map(FamilyMember::getUserId)
                .distinct()
                .toList();

        // 获取这些家庭的宝宝拥有者ID
        LambdaQueryWrapper<Baby> babyWrapper = new LambdaQueryWrapper<>();
        babyWrapper.in(Baby::getFamilyId, familyIds)
                   .eq(Baby::getDeleted, 0);
        List<Baby> familyBabies = babyMapper.selectList(babyWrapper);

        List<Long> babyOwnerIds = familyBabies.stream()
                .map(Baby::getUserId)
                .distinct()
                .toList();

        // 合并所有用户ID
        Set<Long> allUserIds = new HashSet<>(memberUserIds);
        allUserIds.addAll(babyOwnerIds);

        return new ArrayList<>(allUserIds);
    }

    public List<Baby> getSharedBabies(Long userId) {
        List<Long> familyUserIds = getFamilyUserIds(userId);

        LambdaQueryWrapper<Baby> wrapper = new LambdaQueryWrapper<>();
        wrapper.in(Baby::getUserId, familyUserIds)
               .eq(Baby::getDeleted, 0);
        return babyMapper.selectList(wrapper);
    }

    @Transactional
    public void requestJoin(Long babyId, Long userId, String username) {
        // 查找宝宝
        Baby baby = babyMapper.selectById(babyId);
        if (baby == null || baby.getDeleted() == 1) {
            throw new BusinessException("宝宝不存在");
        }

        Long familyId = baby.getFamilyId();

        // 检查是否已经是家庭成员
        LambdaQueryWrapper<FamilyMember> memberWrapper = new LambdaQueryWrapper<>();
        memberWrapper.eq(FamilyMember::getFamilyId, familyId)
                    .eq(FamilyMember::getUserId, userId)
                    .eq(FamilyMember::getDeleted, 0);
        if (familyMemberMapper.selectCount(memberWrapper) > 0) {
            throw new BusinessException("您已经是家庭成员");
        }

        // 检查是否有待处理的申请
        LambdaQueryWrapper<FamilyRequest> requestWrapper = new LambdaQueryWrapper<>();
        requestWrapper.eq(FamilyRequest::getFamilyId, familyId)
                     .eq(FamilyRequest::getUserId, userId)
                     .eq(FamilyRequest::getDeleted, 0)
                     .eq(FamilyRequest::getStatus, "pending");
        if (familyRequestMapper.selectCount(requestWrapper) > 0) {
            throw new BusinessException("您已有待处理的申请");
        }

        // 创建申请
        FamilyRequest request = new FamilyRequest();
        request.setFamilyId(familyId);
        request.setBabyId(babyId);
        request.setUserId(userId);
        request.setUsername(username);
        request.setStatus("pending");
        familyRequestMapper.insert(request);
    }

    public List<FamilyRequest> getPendingRequests(Long userId) {
        // 获取用户作为主人的宝宝所在的家庭
        LambdaQueryWrapper<Baby> babyWrapper = new LambdaQueryWrapper<>();
        babyWrapper.eq(Baby::getUserId, userId).eq(Baby::getDeleted, 0);
        List<Baby> myBabies = babyMapper.selectList(babyWrapper);

        if (myBabies.isEmpty()) {
            return new ArrayList<>();
        }

        List<Long> familyIds = myBabies.stream().map(Baby::getFamilyId).distinct().toList();

        LambdaQueryWrapper<FamilyRequest> wrapper = new LambdaQueryWrapper<>();
        wrapper.in(FamilyRequest::getFamilyId, familyIds)
               .eq(FamilyRequest::getDeleted, 0)
               .eq(FamilyRequest::getStatus, "pending");
        return familyRequestMapper.selectList(wrapper);
    }

    @Transactional
    public void approveRequest(Long requestId, Long approverUserId) {
        FamilyRequest request = familyRequestMapper.selectById(requestId);
        if (request == null || request.getDeleted() == 1) {
            throw new BusinessException("申请不存在");
        }

        if (!"pending".equals(request.getStatus())) {
            throw new BusinessException("申请已处理");
        }

        // 验证审批人是否是该家庭的主人
        Baby baby = babyMapper.selectById(request.getBabyId());
        if (baby == null || !baby.getUserId().equals(approverUserId)) {
            throw new BusinessException("您没有权限审批此申请");
        }

        // 更新申请状态为approved
        request.setStatus("approved");
        familyRequestMapper.updateById(request);

        // 添加家庭成员
        FamilyMember member = new FamilyMember();
        member.setFamilyId(request.getFamilyId());
        member.setUserId(request.getUserId());
        member.setRole("成员");
        member.setStatus("approved");
        familyMemberMapper.insert(member);
    }

    @Transactional
    public void rejectRequest(Long requestId, Long approverUserId) {
        FamilyRequest request = familyRequestMapper.selectById(requestId);
        if (request == null || request.getDeleted() == 1) {
            throw new BusinessException("申请不存在");
        }

        if (!"pending".equals(request.getStatus())) {
            throw new BusinessException("申请已处理");
        }

        // 验证审批人是否是该家庭的主人
        Baby baby = babyMapper.selectById(request.getBabyId());
        if (baby == null || !baby.getUserId().equals(approverUserId)) {
            throw new BusinessException("您没有权限审批此申请");
        }

        // 更新申请状态为rejected
        request.setStatus("rejected");
        familyRequestMapper.updateById(request);
    }

    public void addFamilyMember(Long familyId, String username, String role) {
        // 根据用户名查找用户
        LambdaQueryWrapper<User> userWrapper = new LambdaQueryWrapper<>();
        userWrapper.eq(User::getUsername, username).eq(User::getDeleted, 0);
        User user = userMapper.selectOne(userWrapper);

        if (user == null) {
            throw new BusinessException("用户不存在");
        }

        // 检查是否已经是家庭成员
        LambdaQueryWrapper<FamilyMember> memberWrapper = new LambdaQueryWrapper<>();
        memberWrapper.eq(FamilyMember::getFamilyId, familyId)
                    .eq(FamilyMember::getUserId, user.getId())
                    .eq(FamilyMember::getDeleted, 0);

        if (familyMemberMapper.selectCount(memberWrapper) > 0) {
            throw new BusinessException("该用户已是家庭成员");
        }

        // 添加家庭成员
        FamilyMember member = new FamilyMember();
        member.setFamilyId(familyId);
        member.setUserId(user.getId());
        member.setRole(role);
        member.setStatus("approved");
        familyMemberMapper.insert(member);
    }

    public List<User> getFamilyMembers(Long familyId) {
        LambdaQueryWrapper<FamilyMember> wrapper = new LambdaQueryWrapper<>();
        wrapper.eq(FamilyMember::getFamilyId, familyId)
               .eq(FamilyMember::getDeleted, 0)
               .eq(FamilyMember::getStatus, "approved");
        List<FamilyMember> members = familyMemberMapper.selectList(wrapper);

        List<Long> userIds = members.stream()
                .map(FamilyMember::getUserId)
                .toList();

        if (userIds.isEmpty()) {
            return new ArrayList<>();
        }

        LambdaQueryWrapper<User> userWrapper = new LambdaQueryWrapper<>();
        userWrapper.in(User::getId, userIds).eq(User::getDeleted, 0);
        return userMapper.selectList(userWrapper);
    }
}