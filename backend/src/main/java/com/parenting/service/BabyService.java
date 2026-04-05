package com.parenting.service;

import com.baomidou.mybatisplus.core.conditions.query.LambdaQueryWrapper;
import com.baomidou.mybatisplus.extension.service.impl.ServiceImpl;
import com.parenting.entity.Baby;
import com.parenting.exception.BusinessException;
import com.parenting.mapper.BabyMapper;
import lombok.RequiredArgsConstructor;
import org.springframework.stereotype.Service;

import java.util.List;

@Service
@RequiredArgsConstructor
public class BabyService extends ServiceImpl<BabyMapper, Baby> {

    private final BabyMapper babyMapper;

    public List<Baby> getBabiesByUserId(Long userId) {
        LambdaQueryWrapper<Baby> wrapper = new LambdaQueryWrapper<>();
        wrapper.eq(Baby::getUserId, userId).eq(Baby::getDeleted, 0);
        return babyMapper.selectList(wrapper);
    }

    public Baby getBabyById(Long id, Long userId) {
        Baby baby = babyMapper.selectById(id);
        if (baby == null || !baby.getUserId().equals(userId)) {
            throw new BusinessException("宝宝不存在");
        }
        return baby;
    }

    public Baby addBaby(Baby baby, Long userId) {
        baby.setUserId(userId);
        baby.setFamilyId(userId); // 创建者是家庭的主人
        babyMapper.insert(baby);
        return baby;
    }

    public Baby updateBaby(Long id, Baby baby, Long userId) {
        Baby existBaby = getBabyById(id, userId);
        existBaby.setName(baby.getName());
        existBaby.setGender(baby.getGender());
        existBaby.setBirthDate(baby.getBirthDate());
        existBaby.setAvatar(baby.getAvatar());
        babyMapper.updateById(existBaby);
        return existBaby;
    }

    public void deleteBaby(Long id, Long userId) {
        Baby baby = getBabyById(id, userId);
        babyMapper.deleteById(baby.getId());
    }
}
