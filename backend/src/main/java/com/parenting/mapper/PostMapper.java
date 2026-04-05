package com.parenting.mapper;

import com.baomidou.mybatisplus.core.mapper.BaseMapper;
import com.parenting.entity.Post;
import org.apache.ibatis.annotations.Mapper;

@Mapper
public interface PostMapper extends BaseMapper<Post> {
}
