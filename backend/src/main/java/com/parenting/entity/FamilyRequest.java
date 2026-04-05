package com.parenting.entity;

import com.baomidou.mybatisplus.annotation.*;
import lombok.Data;
import java.time.LocalDateTime;

@Data
@TableName("family_request")
public class FamilyRequest {

    @TableId(type = IdType.AUTO)
    private Long id;

    private Long familyId;

    private Long babyId;

    private Long userId;

    private String username;

    private String status;

    @TableField(fill = FieldFill.INSERT)
    private LocalDateTime createTime;

    @TableLogic
    private Integer deleted;
}