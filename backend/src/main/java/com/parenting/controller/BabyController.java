package com.parenting.controller;

import com.parenting.dto.Result;
import com.parenting.entity.Baby;
import com.parenting.service.BabyService;
import com.parenting.util.JwtUtil;
import jakarta.servlet.http.HttpServletRequest;
import lombok.RequiredArgsConstructor;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.multipart.MultipartFile;

import java.io.File;
import java.io.IOException;
import java.util.Collections;
import java.util.List;

@RestController
@RequestMapping("/api/baby")
@RequiredArgsConstructor
public class BabyController {

    private final BabyService babyService;

    @Value("${jwt.secret}")
    private String jwtSecret;

    @GetMapping
    public Result<?> getBabies(HttpServletRequest request) {
        Long userId = getUserIdFromRequest(request);
        return Result.success(babyService.getBabiesByUserId(userId));
    }

    @GetMapping("/{id}")
    public Result<?> getBaby(@PathVariable Long id, HttpServletRequest request) {
        Long userId = getUserIdFromRequest(request);
        return Result.success(babyService.getBabyById(id, userId));
    }

    @PostMapping
    public Result<?> addBaby(@RequestBody Baby baby, HttpServletRequest request) {
        Long userId = getUserIdFromRequest(request);
        return Result.success(babyService.addBaby(baby, userId));
    }

    @PutMapping("/{id}")
    public Result<?> updateBaby(@PathVariable Long id, @RequestBody Baby baby, HttpServletRequest request) {
        Long userId = getUserIdFromRequest(request);
        return Result.success(babyService.updateBaby(id, baby, userId));
    }

    @DeleteMapping("/{id}")
    public Result<?> deleteBaby(@PathVariable Long id, HttpServletRequest request) {
        Long userId = getUserIdFromRequest(request);
        babyService.deleteBaby(id, userId);
        return Result.success();
    }

    @PostMapping("/{id}/avatar")
    public Result<?> uploadAvatar(@PathVariable Long id, @RequestParam("file") MultipartFile file, HttpServletRequest request) {
        Long userId = getUserIdFromRequest(request);
        try {
            // 验证宝宝属于当前用户
            Baby baby = babyService.getBabyById(id, userId);

            // 创建上传目录
            String uploadDir = System.getProperty("user.dir") + "/uploads/baby-avatars/";
            File dir = new File(uploadDir);
            if (!dir.exists()) {
                dir.mkdirs();
            }

            // 生成文件名
            String originalFilename = file.getOriginalFilename();
            String extension = originalFilename != null && originalFilename.contains(".")
                    ? originalFilename.substring(originalFilename.lastIndexOf("."))
                    : ".jpg";
            String filename = "baby_" + id + "_" + System.currentTimeMillis() + extension;

            // 保存文件
            File destFile = new File(uploadDir + filename);
            file.transferTo(destFile);

            // 更新宝宝头像
            baby.setAvatar("/uploads/baby-avatars/" + filename);
            babyService.updateBaby(id, baby, userId);

            return Result.success(Collections.singletonMap("avatar", baby.getAvatar()));
        } catch (IOException e) {
            return Result.error("上传失败");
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
