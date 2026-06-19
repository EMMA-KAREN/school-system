class Config:
    SQLALCHEMY_DATABASE_URI = "mysql+pymysql://schooluser:SchoolSystem2026@localhost/school_db"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    JWT_SECRET_KEY = "secret-key"