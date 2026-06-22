from app.crud.base import CRUDBase
from app.models.post import Post


class CRUDPost(CRUDBase[Post]):
    pass


crud_post = CRUDPost(Post)
