package com.parenting.controller;

import com.parenting.dto.Result;
import com.parenting.entity.Baby;
import com.parenting.entity.User;
import com.parenting.service.UserService;
import com.parenting.service.GrowthService;
import com.parenting.service.DiaryService;
import com.parenting.service.FamilyMemberService;
import com.parenting.util.JwtUtil;
import jakarta.servlet.http.HttpServletRequest;
import lombok.RequiredArgsConstructor;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.multipart.MultipartFile;

import java.io.File;
import java.io.IOException;
import java.util.*;

@RestController
@RequestMapping("/api/user")
@RequiredArgsConstructor
public class UserController {

    private final UserService userService;
    private final GrowthService growthService;
    private final DiaryService diaryService;
    private final FamilyMemberService familyMemberService;

    @Value("${jwt.secret}")
    private String jwtSecret;

    @GetMapping("/info")
    public Result<?> getUserInfo(HttpServletRequest request) {
        Long userId = getUserIdFromRequest(request);
        Map<String, Object> result = userService.getUserInfo(userId);
        // 添加共享宝宝
        List<Baby> sharedBabies = familyMemberService.getSharedBabies(userId);
        result.put("babies", sharedBabies);
        return Result.success(result);
    }

    @GetMapping("/stats")
    public Result<?> getUserStats(HttpServletRequest request) {
        Long userId = getUserIdFromRequest(request);
        Map<String, Object> userInfo = userService.getUserInfo(userId);
        List<Baby> babies = familyMemberService.getSharedBabies(userId);
        List<Long> babyIds = babies.stream().map(Baby::getId).toList();

        Long growthCount = growthService.getGrowthRecordCount(babyIds);
        Long diaryCount = diaryService.getDiaryCount(userId);

        Map<String, Object> stats = new HashMap<>();
        stats.put("babyCount", babies.size());
        stats.put("growthCount", growthCount);
        stats.put("diaryCount", diaryCount);
        return Result.success(stats);
    }

    @PutMapping("/info")
    public Result<?> updateUserInfo(HttpServletRequest request, @RequestBody User user) {
        Long userId = getUserIdFromRequest(request);
        user.setId(userId);
        return Result.success(userService.updateById(user));
    }

    @PostMapping("/avatar")
    public Result<?> uploadAvatar(HttpServletRequest request, @RequestParam("file") MultipartFile file) {
        Long userId = getUserIdFromRequest(request);
        try {
            String uploadDir = System.getProperty("user.dir") + "/uploads/avatars/";
            File dir = new File(uploadDir);
            if (!dir.exists()) {
                dir.mkdirs();
            }

            String originalFilename = file.getOriginalFilename();
            String extension = originalFilename != null && originalFilename.contains(".")
                    ? originalFilename.substring(originalFilename.lastIndexOf("."))
                    : ".jpg";
            String filename = "avatar_" + userId + "_" + System.currentTimeMillis() + extension;

            File destFile = new File(uploadDir + filename);
            file.transferTo(destFile);

            User user = new User();
            user.setId(userId);
            user.setAvatar("/uploads/avatars/" + filename);
            userService.updateById(user);

            return Result.success(Collections.singletonMap("avatar", user.getAvatar()));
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
