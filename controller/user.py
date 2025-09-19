from fastapi import HTTPException
# import random
from schema.user_schema import Follow , Block



user_db = [
    {"id":1,"name":"neelam"},
    {"id":2,"name":"sam"},
    {"id":3,"name":"ritu"}
]

follow=[{"followed_by":1,"followed_to":2},{"followed_by":2,"followed_to":3}]

block=[{"block_by":2,"block_to":1},{"block_by":3,"block_to":2}]

def followuser(fu):
    for i in follow:
        if i["followed_by"]==fu.followed_by and i["followed_to"]==fu.followed_to:
            return {"sucess":True,"status":200,"message":"user already follow hai"}
    for user in user_db:
        if user["id"]==fu.followed_by:
            for x in user_db:
                if x["followed_to"]==fu.followed_to:
                    follow.append(fu.dict())
                    return {"sucess":True,"status":200,"message":"follow sucessfully"}
            raise HTTPException(status_code=404,detail="user not found")
    raise HTTPException(status_code=404,detail="user not found")


def unfollowuser(fu):
    for i in follow:
        if i["followed_by"]==fu.followed_by and i["followed_to"]==fu.followed_to:
            follow.remove(i)
            return{"sucess":True,"status":200,"message":"unfollow sucessfully"}
    raise HTTPException(status_code=404,detail="user already unfollow hai")


def follower_no(f):
    follower=[]
    for i in follow:
        if i["followed_to"]==f.followed_to:
            follower.append(i["followed_by"])
    if len(follower)>0:
        for x in block:
            if x["block_to"]==f or x["block_by"]==f:
                if x["block_to"] in follower:
                    follower.remove(x["block_to"])
                if x["block_by"] in follower:
                    follower.remove(x["block_by"])
    if len(follower)>0:
        return {"sucess":True,"status":200,"message":"follower get sucessfully","total_follower":len(follower),"followers":follower}   
    raise HTTPException(status_code=409,detail="no follower now")  


def following_no(f):
    following=[]
    for i in follow:
        if i["followed_by"]==f:
            following.append(i["followed_to"])
    if len(following)>0:
        for x in block:
            if x["block_to"]==f or x["block_by"]==f:
                if x["block_to"] in following:
                    following.remove(x["block_to"])
                if x["block_by"] in following:
                    following.remove(x["block_by"])
    if len(following)>0:
        return {"sucess":True,"status":200,"message":"following get sucessfully","total_following":len(following)}
    raise HTTPException(status_code=409,detail="not following now")



def blockuser(bu):
    for i in block:
        if i["block_by"]==bu.block_by and i["block_to"]==bu.block_to:
            return{"sucess":True,"status":200,"message":"already block"}
    for user in user_db:
        if user["id"]==bu.block_by:
            for x in user_db:
                if x["id"]==bu.block_to:
                    block.append(bu.dict())
                    return{"sucess":True,"status":200,"message":"block sucessfully"}
            raise HTTPException(status_code=409,detail="user not found")
    raise HTTPException(status_code=409,detail="user not found")

def unblockuser(bu):
    for i in block:
        if i["block_by"]==bu.block_by and i["block_to"]==bu.block_to:
            block.remove(i)
            return{"sucess":True,"status":200,"message":"unblock sucessfully"}
    raise HTTPException(status_code=409,detail="already not block")