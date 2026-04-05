package com.parenting.service;

import com.baomidou.mybatisplus.core.conditions.query.LambdaQueryWrapper;
import com.baomidou.mybatisplus.extension.plugins.pagination.Page;
import com.baomidou.mybatisplus.extension.service.impl.ServiceImpl;
import com.parenting.entity.GrowthRecord;
import com.parenting.entity.VaccineRecord;
import com.parenting.mapper.GrowthRecordMapper;
import com.parenting.mapper.VaccineRecordMapper;
import lombok.RequiredArgsConstructor;
import org.springframework.stereotype.Service;

import java.util.List;

@Service
@RequiredArgsConstructor
public class GrowthService extends ServiceImpl<GrowthRecordMapper, GrowthRecord> {

    private final GrowthRecordMapper growthRecordMapper;
    private final VaccineRecordMapper vaccineRecordMapper;

    public Page<GrowthRecord> getGrowthRecords(Long babyId, int page, int size) {
        Page<GrowthRecord> recordPage = new Page<>(page, size);
        LambdaQueryWrapper<GrowthRecord> wrapper = new LambdaQueryWrapper<>();
        wrapper.eq(GrowthRecord::getBabyId, babyId)
               .eq(GrowthRecord::getDeleted, 0)
               .orderByDesc(GrowthRecord::getRecordDate);
        return growthRecordMapper.selectPage(recordPage, wrapper);
    }

    public Long getGrowthRecordCount(List<Long> babyIds) {
        if (babyIds == null || babyIds.isEmpty()) {
            return 0L;
        }
        LambdaQueryWrapper<GrowthRecord> wrapper = new LambdaQueryWrapper<>();
        wrapper.in(GrowthRecord::getBabyId, babyIds)
               .eq(GrowthRecord::getDeleted, 0);
        return growthRecordMapper.selectCount(wrapper);
    }

    public GrowthRecord addGrowthRecord(GrowthRecord record) {
        growthRecordMapper.insert(record);
        return record;
    }

    public GrowthRecord updateGrowthRecord(GrowthRecord record) {
        growthRecordMapper.updateById(record);
        return record;
    }

    public void deleteGrowthRecord(Long id) {
        growthRecordMapper.deleteById(id);
    }

    public List<VaccineRecord> getVaccineRecords(Long babyId) {
        LambdaQueryWrapper<VaccineRecord> wrapper = new LambdaQueryWrapper<>();
        wrapper.eq(VaccineRecord::getBabyId, babyId)
               .eq(VaccineRecord::getDeleted, 0)
               .orderByDesc(VaccineRecord::getVaccineDate);
        return vaccineRecordMapper.selectList(wrapper);
    }

    public VaccineRecord addVaccineRecord(VaccineRecord record) {
        vaccineRecordMapper.insert(record);
        return record;
    }

    public VaccineRecord updateVaccineRecord(VaccineRecord record) {
        vaccineRecordMapper.updateById(record);
        return record;
    }

    public void deleteVaccineRecord(Long id) {
        vaccineRecordMapper.deleteById(id);
    }
}
