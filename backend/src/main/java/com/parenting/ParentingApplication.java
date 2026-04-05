package com.parenting;

import org.mybatis.spring.annotation.MapperScan;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;

@SpringBootApplication
@MapperScan("com.parenting.mapper")
public class ParentingApplication {

    public static void main(String[] args) {
        SpringApplication.run(ParentingApplication.class, args);
    }
}
