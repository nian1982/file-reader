from core.database.base import DatabaseAdapter

class BaseRepository:
    
    def __init__(self, db: DatabaseAdapter):
        self.db = db