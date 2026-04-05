package com.parenting.controller;

import com.baomidou.mybatisplus.extension.plugins.pagination.Page;
import com.parenting.dto.Result;
import com.parenting.entity.GrowthRecord;
import com.parenting.entity.VaccineRecord;
import com.parenting.service.GrowthService;
import com.parenting.util.JwtUtil;
import jakarta.servlet.http.HttpServletRequest;
import lombok.RequiredArgsConstructor;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.web.bind.annotation.*;

@RestController
@RequestMapping("/api/growth")
@RequiredArgsConstructor
public class GrowthController {

    private final GrowthService growthService;

    @Value("${jwt.secret}")
    private String jwtSecret;

    @GetMapping("/records")
    public Result<?> getGrowthRecords(
            @RequestParam Long babyId,
            @RequestParam(defaultValue = "1") int page,
            @RequestParam(defaultValue = "10") int size) {
        return Result.success(growthService.getGrowthRecords(babyId, page, size));
    }

    @PostMapping("/record")
    public Result<?> addGrowthRecord(@RequestBody GrowthRecord record) {
        return Result.success(growthService.addGrowthRecord(record));
    }

    @PutMapping("/record/{id}")
    public Result<?> updateGrowthRecord(@PathVariable Long id, @RequestBody GrowthRecord record) {
        record.setId(id);
        return Result.success(growthService.updateGrowthRecord(record));
    }

    @DeleteMapping("/record/{id}")
    public Result<?> deleteGrowthRecord(@PathVariable Long id) {
        growthService.deleteGrowthRecord(id);
        return Result.success();
    }

    @GetMapping("/vaccines")
    public Result<?> getVaccineRecords(@RequestParam Long babyId) {
        return Result.success(growthService.getVaccineRecords(babyId));
    }

    @PostMapping("/vaccine")
    public Result<?> addVaccineRecord(@RequestBody VaccineRecord record) {
        return Result.success(growthService.addVaccineRecord(record));
    }

    @PutMapping("/vaccine/{id}")
    public Result<?> updateVaccineRecord(@PathVariable Long id, @RequestBody VaccineRecord record) {
        record.setId(id);
        return Result.success(growthService.updateVaccineRecord(record));
    }

    @DeleteMapping("/vaccine/{id}")
    public Result<?> deleteVaccineRecord(@PathVariable Long id) {
        growthService.deleteVaccineRecord(id);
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
