# 模块化路由
from fastapi import HTTPException

from fastapi import APIRouter, Depends, Query
from setuptools.command.alias import alias
from sqlalchemy.ext.asyncio import AsyncSession

from crud import news
from config.db_config import get_database

# 创建APIRouter实例
router = APIRouter(prefix="/api/news",tags=["news"])

# 新闻分类
@router.get("/categories")
async def get_categories(
        skip: int = 0,
        limit: int = 100,
        db:AsyncSession = Depends(get_database)
):
    categories = await news.get_categories(db,skip,limit)
    return {
        "code":200,
        "message":"success",
        "data": categories
    }

# 新闻列表
@router.get("/list")
async def get_news_list(
        category_id:int =  Query(...,alias = "categoryId"),
        page:int = 1,
        page_size:int = Query(10,le = 100,alias = "pageSize"),
        db:AsyncSession = Depends(get_database)
):
    offset = (page - 1) * page_size
    news_list = await news.get_news_list(db,category_id,offset,page_size)
    total = await news.get_news_count(db, category_id)
    has_more = (offset + len(news_list)) < total
    return{
        "code": 200,
        "message": "success",
        "data":{
            "list":news_list,
            "total":total,
            "hasMore":has_more
        }
    }

# 新闻详情
@router.get("/detail")
async def get_news_detail(
        news_id:int = Query(...,alias = "id"),
        db:AsyncSession = Depends(get_database)
):
    news_detail = await news.get_news_detail(db,news_id)
    if not news_detail:
        raise HTTPException(status_code = 404,detail = "This news does not exist")

    view_res = await news.increase_news_views(db,news_detail.id)
    if not view_res:
        return HTTPException(status_code = 404,detail="This news does not exist")

    related_news = await news.get_related_news(db,news_detail.id,news_detail.category_id)

    return{
        "code":200,
        "message":"success",
        "data":{
            "id":news_detail.id,
            "title":news_detail.title,
            "content":news_detail.content,
            "image":news_detail.image,
            "author":news_detail.author,
            "publishTime":news_detail.publish_time,
            "category":news_detail.category_id,
            "views":news_detail.views,
            "relatedNews": related_news
        }
    }