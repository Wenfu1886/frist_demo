package com.parenting.entity;

import com.baomidou.mybatisplus.annotation.*;
import lombok.Data;
import java.time.LocalDate;
import java.time.LocalDateTime;

@Data
@TableName("vaccine_record")
public class VaccineRecord {

    @TableId(type = IdType.AUTO)
    private Long id;

    private Long babyId;

    private String vaccineName;

    private LocalDate vaccineDate;

    private LocalDate nextDate;

    private String hospital;

    private String remark;

    @TableField(fill = FieldFill.INSERT)
    private LocalDateTime createTime;

    @TableField(fill = FieldFill.INSERT_UPDATE)
    private LocalDateTime updateTime;

    @TableLogic
    private Integer deleted;
}
