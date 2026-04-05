@echo off
set MAVEN_OPTS=-Xmx512m -Xms256m
cd /d d:\workspace\frist_demo\backend
"C:\tools\apache-maven-3.9.9\bin\mvn.cmd" spring-boot:run