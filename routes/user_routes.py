from fastapi import APIRouter
from controller.user import followuser , unfollowuser , follower_no , following_no , blockuser , unblockuser
from schema.user_schema import Follow , Block

router = APIRouter()

@router.post("/follow")
def follow_user(followdata:Follow):
    return followuser(followdata)

@router.post("/unfollow")
def unfollow_user(followdata:Follow):
    return unfollowuser(followdata)

@router.get("/follower/(id)")
def followers(id:int):
    return follower_no(id)

@router.get("/following/(id)")
def followings(id:int):
    return following_no(id)

@router.post("/block")
def block_user(blockdata:Block):
    return blockuser(blockdata)

@router.patch("/unblock")
def unblock_user(blockdata:Block):
    return unblockuser(blockdata)