package com.parenting.controller;

import com.baomidou.mybatisplus.extension.plugins.pagination.Page;
import com.parenting.dto.Result;
import com.parenting.entity.Post;
import com.parenting.service.CommunityService;
import lombok.RequiredArgsConstructor;
import org.springframework.web.bind.annotation.*;

@RestController
@RequestMapping("/api/community")
@RequiredArgsConstructor
public class CommunityController {

    private final CommunityService communityService;

    @GetMapping("/posts")
    public Result<?> getPosts(
            @RequestParam(required = false) String category,
            @RequestParam(defaultValue = "1") int page,
            @RequestParam(defaultValue = "10") int size) {
        return Result.success(communityService.getPosts(category, page, size));
    }

    @GetMapping("/post/{id}")
    public Result<?> getPost(@PathVariable Long id) {
        return Result.success(communityService.getPostById(id));
    }

    @PostMapping("/post")
    public Result<?> addPost(@RequestBody Post post) {
        return Result.success(communityService.addPost(post));
    }

    @PutMapping("/post/{id}")
    public Result<?> updatePost(@PathVariable Long id, @RequestBody Post post) {
        post.setId(id);
        return Result.success(communityService.updatePost(post));
    }

    @DeleteMapping("/post/{id}")
    public Result<?> deletePost(@PathVariable Long id) {
        communityService.deletePost(id);
        return Result.success();
    }

    @PostMapping("/post/{id}/like")
    public Result<?> likePost(@PathVariable Long id) {
        return Result.success(communityService.likePost(id));
    }

    @GetMapping("/post/{id}/comments")
    public Result<?> getComments(@PathVariable Long id) {
        return Result.success(communityService.getComments(id));
    }

    @PostMapping("/comment")
    public Result<?> addComment(@RequestBody com.parenting.entity.Comment comment) {
        return Result.success(communityService.addComment(comment));
    }
}
