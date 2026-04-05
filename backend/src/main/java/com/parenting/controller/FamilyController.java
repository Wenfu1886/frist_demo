package com.parenting.controller;

import com.parenting.dto.Result;
import com.parenting.entity.Baby;
import com.parenting.entity.FamilyRequest;
import com.parenting.service.FamilyMemberService;
import com.parenting.util.JwtUtil;
import jakarta.servlet.http.HttpServletRequest;
import lombok.RequiredArgsConstructor;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.web.bind.annotation.*;

import java.util.List;
import java.util.Map;

@RestController
@RequestMapping("/api/family")
@RequiredArgsConstructor
public class FamilyController {

    private final FamilyMemberService familyMemberService;

    @Value("${jwt.secret}")
    private String jwtSecret;

    @GetMapping("/babies")
    public Result<?> getSharedBabies(HttpServletRequest request) {
        Long userId = getUserIdFromRequest(request);
        List<Baby> babies = familyMemberService.getSharedBabies(userId);
        return Result.success(babies);
    }

    @GetMapping("/members")
    public Result<?> getFamilyMembers(HttpServletRequest request) {
        Long userId = getUserIdFromRequest(request);
        List<Long> familyIds = familyMemberService.getFamilyUserIds(userId);
        if (familyIds.size() == 1 && familyIds.get(0).equals(userId)) {
            return Result.success(List.of());
        }
        return Result.success(List.of());
    }

    // 通过宝宝ID申请加入家庭
    @PostMapping("/request-join")
    public Result<?> requestJoin(HttpServletRequest request, @RequestBody Map<String, Object> body) {
        Long userId = getUserIdFromRequest(request);
        Long babyId = ((Number) body.get("babyId")).longValue();
        String username = (String) body.get("username");

        familyMemberService.requestJoin(babyId, userId, username);
        return Result.success("申请已提交，请等待宝宝主人审批");
    }

    // 获取待处理的加入申请（只有宝宝主人能看到）
    @GetMapping("/pending-requests")
    public Result<?> getPendingRequests(HttpServletRequest request) {
        Long userId = getUserIdFromRequest(request);
        List<FamilyRequest> requests = familyMemberService.getPendingRequests(userId);
        return Result.success(requests);
    }

    // 审批申请（通过或拒绝）
    @PostMapping("/handle-request")
    public Result<?> handleRequest(HttpServletRequest request, @RequestBody Map<String, Object> body) {
        Long userId = getUserIdFromRequest(request);
        Long requestId = ((Number) body.get("requestId")).longValue();
        String action = (String) body.get("action"); // "approve" or "reject"

        if ("approve".equals(action)) {
            familyMemberService.approveRequest(requestId, userId);
            return Result.success("已批准该申请");
        } else if ("reject".equals(action)) {
            familyMemberService.rejectRequest(requestId, userId);
            return Result.success("已拒绝该申请");
        } else {
            return Result.error("无效的操作");
        }
    }

    private Long getUserIdFromRequest(HttpServletRequest request) {
        String authHeader = request.getHeader("Authorization");
        if (authHeader == null || !authHeader.startsWith("Bearer ")) {
            throw new com.parenting.exception.BusinessException("未登录");
        }
        String token = authHeader.substring(7);
        return JwtUtil.getUserId(token, jwtSecret);
    }
}