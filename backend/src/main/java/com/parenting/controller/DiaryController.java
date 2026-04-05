package com.parenting.controller;

import com.baomidou.mybatisplus.extension.plugins.pagination.Page;
import com.parenting.dto.Result;
import com.parenting.entity.Diary;
import com.parenting.service.DiaryService;
import com.parenting.util.JwtUtil;
import jakarta.servlet.http.HttpServletRequest;
import lombok.RequiredArgsConstructor;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.web.bind.annotation.*;

@RestController
@RequestMapping("/api/diary")
@RequiredArgsConstructor
public class DiaryController {

    private final DiaryService diaryService;

    @Value("${jwt.secret}")
    private String jwtSecret;

    @GetMapping
    public Result<?> getDiaries(
            HttpServletRequest request,
            @RequestParam(defaultValue = "1") int page,
            @RequestParam(defaultValue = "10") int size) {
        Long userId = getUserIdFromRequest(request);
        Page<Diary> diaries = diaryService.getDiariesByUserId(userId, page, size);
        return Result.success(diaries);
    }

    @GetMapping("/{id}")
    public Result<?> getDiary(@PathVariable Long id, HttpServletRequest request) {
        Long userId = getUserIdFromRequest(request);
        Diary diary = diaryService.getById(id);
        if (diary == null || !diary.getUserId().equals(userId)) {
            return Result.error("日记不存在");
        }
        return Result.success(diary);
    }

    @PostMapping
    public Result<?> addDiary(@RequestBody Diary diary, HttpServletRequest request) {
        Long userId = getUserIdFromRequest(request);
        return Result.success(diaryService.addDiary(diary, userId));
    }

    @PutMapping("/{id}")
    public Result<?> updateDiary(@PathVariable Long id, @RequestBody Diary diary, HttpServletRequest request) {
        Long userId = getUserIdFromRequest(request);
        return Result.success(diaryService.updateDiary(id, diary, userId));
    }

    @DeleteMapping("/{id}")
    public Result<?> deleteDiary(@PathVariable Long id, HttpServletRequest request) {
        Long userId = getUserIdFromRequest(request);
        diaryService.deleteDiary(id, userId);
        return Result.success();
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
