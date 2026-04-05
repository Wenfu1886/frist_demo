package com.parenting.service;

import com.baomidou.mybatisplus.core.conditions.query.LambdaQueryWrapper;
import com.baomidou.mybatisplus.extension.plugins.pagination.Page;
import com.baomidou.mybatisplus.extension.service.impl.ServiceImpl;
import com.parenting.entity.Diary;
import com.parenting.exception.BusinessException;
import com.parenting.mapper.DiaryMapper;
import lombok.RequiredArgsConstructor;
import org.springframework.stereotype.Service;

import java.util.List;

@Service
@RequiredArgsConstructor
public class DiaryService extends ServiceImpl<DiaryMapper, Diary> {

    private final DiaryMapper diaryMapper;

    public Page<Diary> getDiariesByUserId(Long userId, int page, int size) {
        Page<Diary> diaryPage = new Page<>(page, size);
        LambdaQueryWrapper<Diary> wrapper = new LambdaQueryWrapper<>();
        wrapper.eq(Diary::getUserId, userId)
               .eq(Diary::getDeleted, 0)
               .orderByDesc(Diary::getDate);
        return diaryMapper.selectPage(diaryPage, wrapper);
    }

    public Long getDiaryCount(Long userId) {
        LambdaQueryWrapper<Diary> wrapper = new LambdaQueryWrapper<>();
        wrapper.eq(Diary::getUserId, userId)
               .eq(Diary::getDeleted, 0);
        return diaryMapper.selectCount(wrapper);
    }

    public Diary addDiary(Diary diary, Long userId) {
        diary.setUserId(userId);
        diaryMapper.insert(diary);
        return diary;
    }

    public Diary updateDiary(Long id, Diary diary, Long userId) {
        Diary existDiary = getDiaryById(id, userId);
        existDiary.setTitle(diary.getTitle());
        existDiary.setDate(diary.getDate());
        existDiary.setCategory(diary.getCategory());
        existDiary.setMood(diary.getMood());
        existDiary.setContent(diary.getContent());
        existDiary.setImages(diary.getImages());
        diaryMapper.updateById(existDiary);
        return existDiary;
    }

    public void deleteDiary(Long id, Long userId) {
        Diary diary = getDiaryById(id, userId);
        diaryMapper.deleteById(diary.getId());
    }

    private Diary getDiaryById(Long id, Long userId) {
        Diary diary = diaryMapper.selectById(id);
        if (diary == null || !diary.getUserId().equals(userId)) {
            throw new BusinessException("日记不存在");
        }
        return diary;
    }
}
