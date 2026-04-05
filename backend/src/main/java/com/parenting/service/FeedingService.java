package com.parenting.service;

import com.baomidou.mybatisplus.core.conditions.query.LambdaQueryWrapper;
import com.baomidou.mybatisplus.extension.service.impl.ServiceImpl;
import com.parenting.entity.FeedingRecord;
import com.parenting.mapper.FeedingRecordMapper;
import lombok.RequiredArgsConstructor;
import org.springframework.stereotype.Service;

import java.util.List;

@Service
@RequiredArgsConstructor
public class FeedingService extends ServiceImpl<FeedingRecordMapper, FeedingRecord> {

    private final FeedingRecordMapper feedingRecordMapper;

    public List<FeedingRecord> getMilkRecords(Long babyId) {
        LambdaQueryWrapper<FeedingRecord> wrapper = new LambdaQueryWrapper<>();
        wrapper.eq(FeedingRecord::getBabyId, babyId)
               .eq(FeedingRecord::getDeleted, 0)
               .eq(FeedingRecord::getType, "breast")
               .or()
               .eq(FeedingRecord::getBabyId, babyId)
               .eq(FeedingRecord::getDeleted, 0)
               .eq(FeedingRecord::getType, "formula")
               .orderByDesc(FeedingRecord::getDate);
        return feedingRecordMapper.selectList(wrapper);
    }

    public List<FeedingRecord> getSolidFoodRecords(Long babyId) {
        LambdaQueryWrapper<FeedingRecord> wrapper = new LambdaQueryWrapper<>();
        wrapper.eq(FeedingRecord::getBabyId, babyId)
               .eq(FeedingRecord::getDeleted, 0)
               .isNotNull(FeedingRecord::getMealTime)
               .orderByDesc(FeedingRecord::getDate);
        return feedingRecordMapper.selectList(wrapper);
    }

    public FeedingRecord addFeedingRecord(FeedingRecord record) {
        feedingRecordMapper.insert(record);
        return record;
    }

    public FeedingRecord updateFeedingRecord(FeedingRecord record) {
        feedingRecordMapper.updateById(record);
        return record;
    }

    public void deleteFeedingRecord(Long id) {
        feedingRecordMapper.deleteById(id);
    }
}
