package com.parenting.service;

import com.baomidou.mybatisplus.core.conditions.query.LambdaQueryWrapper;
import com.baomidou.mybatisplus.extension.plugins.pagination.Page;
import com.baomidou.mybatisplus.extension.service.impl.ServiceImpl;
import com.parenting.entity.Comment;
import com.parenting.entity.Post;
import com.parenting.mapper.CommentMapper;
import com.parenting.mapper.PostMapper;
import lombok.RequiredArgsConstructor;
import org.springframework.stereotype.Service;

import java.util.List;

@Service
@RequiredArgsConstructor
public class CommunityService extends ServiceImpl<PostMapper, Post> {

    private final PostMapper postMapper;
    private final CommentMapper commentMapper;

    public Page<Post> getPosts(String category, int page, int size) {
        Page<Post> postPage = new Page<>(page, size);
        LambdaQueryWrapper<Post> wrapper = new LambdaQueryWrapper<>();
        if (category != null && !"all".equals(category)) {
            wrapper.eq(Post::getCategory, category);
        }
        wrapper.eq(Post::getDeleted, 0)
               .orderByDesc(Post::getCreateTime);
        return postMapper.selectPage(postPage, wrapper);
    }

    public Post getPostById(Long id) {
        Post post = postMapper.selectById(id);
        if (post != null) {
            post.setViews(post.getViews() == null ? 1 : post.getViews() + 1);
            postMapper.updateById(post);
        }
        return post;
    }

    public Post addPost(Post post) {
        post.setLikes(0);
        post.setCommentCount(0);
        post.setViews(0);
        postMapper.insert(post);
        return post;
    }

    public Post updatePost(Post post) {
        postMapper.updateById(post);
        return post;
    }

    public void deletePost(Long id) {
        postMapper.deleteById(id);
    }

    public Integer likePost(Long id) {
        Post post = postMapper.selectById(id);
        if (post != null) {
            post.setLikes(post.getLikes() == null ? 1 : post.getLikes() + 1);
            postMapper.updateById(post);
            return post.getLikes();
        }
        return 0;
    }

    public List<Comment> getComments(Long postId) {
        LambdaQueryWrapper<Comment> wrapper = new LambdaQueryWrapper<>();
        wrapper.eq(Comment::getPostId, postId)
               .eq(Comment::getDeleted, 0)
               .orderByDesc(Comment::getCreateTime);
        return commentMapper.selectList(wrapper);
    }

    public Comment addComment(Comment comment) {
        commentMapper.insert(comment);
        Post post = postMapper.selectById(comment.getPostId());
        if (post != null) {
            post.setCommentCount(post.getCommentCount() == null ? 1 : post.getCommentCount() + 1);
            postMapper.updateById(post);
        }
        return comment;
    }
}
