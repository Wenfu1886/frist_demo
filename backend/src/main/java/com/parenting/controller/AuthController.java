package com.parenting.controller;

import com.parenting.dto.LoginRequest;
import com.parenting.dto.RegisterRequest;
import com.parenting.dto.Result;
import com.parenting.entity.User;
import com.parenting.service.UserService;
import lombok.RequiredArgsConstructor;
import org.springframework.web.bind.annotation.*;

@RestController
@RequestMapping("/api/auth")
@RequiredArgsConstructor
public class AuthController {

    private final UserService userService;

    @PostMapping("/login")
    public Result<?> login(@RequestBody LoginRequest request) {
        return Result.success(userService.login(request.getUsername(), request.getPassword()));
    }

    @PostMapping("/register")
    public Result<?> register(@RequestBody RegisterRequest request) {
        User user = new User();
        user.setUsername(request.getUsername());
        user.setPassword(request.getPassword());
        user.setPhone(request.getPhone());
        userService.register(user);
        return Result.success();
    }
}
