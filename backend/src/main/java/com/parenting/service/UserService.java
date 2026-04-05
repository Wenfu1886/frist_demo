package com.parenting.service;

import com.baomidou.mybatisplus.core.conditions.query.LambdaQueryWrapper;
import com.baomidou.mybatisplus.extension.service.impl.ServiceImpl;
import com.parenting.entity.User;
import com.parenting.entity.Baby;
import com.parenting.exception.BusinessException;
import com.parenting.mapper.UserMapper;
import com.parenting.mapper.BabyMapper;
import com.parenting.util.JwtUtil;
import lombok.RequiredArgsConstructor;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.stereotype.Service;

import java.util.HashMap;
import java.util.List;
import java.util.Map;

@Service
@RequiredArgsConstructor
public class UserService extends ServiceImpl<UserMapper, User> {

    private final UserMapper userMapper;
    private final BabyMapper babyMapper;

    @Value("${jwt.secret}")
    private String secret;

    @Value("${jwt.expiration}")
    private Long expiration;

    public Map<String, Object> login(String username, String password) {
        LambdaQueryWrapper<User> wrapper = new LambdaQueryWrapper<>();
        wrapper.eq(User::getUsername, username).eq(User::getDeleted, 0);
        User user = userMapper.selectOne(wrapper);

        if (user == null) {
            throw new BusinessException("用户不存在");
        }

        if (!user.getPassword().equals(password)) {
            throw new BusinessException("密码错误");
        }

        String token = JwtUtil.generateToken(user.getId(), user.getUsername(), secret, expiration);

        Map<String, Object> result = new HashMap<>();
        result.put("token", token);
        result.put("userId", user.getId());
        result.put("username", user.getUsername());

        return result;
    }

    public void register(User user) {
        LambdaQueryWrapper<User> wrapper = new LambdaQueryWrapper<>();
        wrapper.eq(User::getUsername, user.getUsername()).eq(User::getDeleted, 0);
        Long count = userMapper.selectCount(wrapper);

        if (count > 0) {
            throw new BusinessException("用户名已存在");
        }

        userMapper.insert(user);
    }

    public Map<String, Object> getUserInfo(Long userId) {
        User user = userMapper.selectById(userId);
        if (user == null) {
            throw new BusinessException("用户不存在");
        }
        user.setPassword(null);

        // 获取该用户的所有宝宝
        LambdaQueryWrapper<Baby> babyWrapper = new LambdaQueryWrapper<>();
        babyWrapper.eq(Baby::getUserId, userId).eq(Baby::getDeleted, 0);
        List<Baby> babies = babyMapper.selectList(babyWrapper);

        Map<String, Object> result = new HashMap<>();
        result.put("userInfo", user);
        result.put("babies", babies);
        return result;
    }
}
