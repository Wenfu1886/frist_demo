package com.parenting.entity;

import com.baomidou.mybatisplus.annotation.*;
import lombok.Data;
import java.math.BigDecimal;
import java.time.LocalDate;
import java.time.LocalDateTime;

@Data
@TableName("growth_record")
public class GrowthRecord {

    @TableId(type = IdType.AUTO)
    private Long id;

    private Long babyId;

    private LocalDate recordDate;

    private BigDecimal height;

    private BigDecimal weight;

    private BigDecimal headCircumference;

    private String milestone;

    private String remark;

    @TableField(fill = FieldFill.INSERT)
    private LocalDateTime createTime;

    @TableField(fill = FieldFill.INSERT_UPDATE)
    private LocalDateTime updateTime;

    @TableLogic
    private Integer deleted;
}
