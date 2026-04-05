package com.parenting.controller;

import com.parenting.dto.Result;
import com.parenting.entity.FeedingRecord;
import com.parenting.service.FeedingService;
import lombok.RequiredArgsConstructor;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@RestController
@RequestMapping("/api/feeding")
@RequiredArgsConstructor
public class FeedingController {

    private final FeedingService feedingService;

    @GetMapping("/records")
    public Result<?> getFeedingRecords(@RequestParam Long babyId, @RequestParam(required = false) String type) {
        if ("milk".equals(type)) {
            return Result.success(feedingService.getMilkRecords(babyId));
        } else {
            return Result.success(feedingService.getSolidFoodRecords(babyId));
        }
    }

    @PostMapping("/record")
    public Result<?> addFeedingRecord(@RequestBody FeedingRecord record) {
        return Result.success(feedingService.addFeedingRecord(record));
    }

    @PutMapping("/record/{id}")
    public Result<?> updateFeedingRecord(@PathVariable Long id, @RequestBody FeedingRecord record) {
        record.setId(id);
        return Result.success(feedingService.updateFeedingRecord(record));
    }

    @DeleteMapping("/record/{id}")
    public Result<?> deleteFeedingRecord(@PathVariable Long id) {
        feedingService.deleteFeedingRecord(id);
        return Result.success();
    }
}
