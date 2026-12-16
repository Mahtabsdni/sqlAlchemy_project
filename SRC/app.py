from sqlalchemy import create_engine, Column, INTEGER, String, Float
from sqlalchemy.orm import declarative_base, session, sessionmaker

engine = create_engine("sqlite:///Movies_IMDB.db", echo=False)
engine.connect()

Base = declarative_base()

class movie_info(Base):
    __tablename__ = "movie"
    id = Column(INTEGER, primary_key=True)
    title = Column(String, nullable=False)
    country = Column(String)
    rate = Column(Float)
    
#===========================================    
class actor_info(Base):
    __tablename__ = "actor"
    id = Column(INTEGER, primary_key=True)
    fullname = Column(String, nullable=False)
    age = Column(INTEGER)
    awards = Column(String)
    
#===========================================
Base.metadata.create_all(engine)

#===========================================
st = sessionmaker(bind=engine)
sessionLocal = st()   

#obj_1 = movie_info(title="Inception", country="USA", rate=9.3)
#sessionLocal.add_all([obj_1, obj_2])
#sessionLocal.commit()

# movie_obj = sessionLocal.query(movie_info).filter_by(title="Inception").first()
# print(movie_obj)
# print("*" * 20)
# print(movie_obj.title)
# print(movie_obj.country)
# print(movie_obj.rate)


# movie_obj = sessionLocal.query(movie_info).filter_by(country="USA", title="Inception").all()
# print(movie_obj)
# for item in movie_obj:
#     print(item.title)
#     print(item.country)
#     print(item.rate)
#     print("*" * 20)


# movie_obj = sessionLocal.query(movie_info).filter(movie_info.rate > 9).all()
# print(movie_obj)
# for item in movie_obj:
#     print(item.title)
#     print(item.country)
#     print(item.rate)
#     print("*" * 20)
    
    
# movie_obj = sessionLocal.query(movie_info).filter(movie_info.title.like("I%")).all()
# print(movie_obj)
# for item in movie_obj:
#     print(item.title)
#     print(item.country)
#     print(item.rate)


# movie_obj = sessionLocal.query(movie_info).filter(movie_info.country.like("U%")).all()
# print(movie_obj)
# for item in movie_obj:
#     print(item.title)
#     print(item.country)
#     print(item.rate)       
    
    
# movie_obj = sessionLocal.query(movie_info).filter_by(title="Inception").first()
# if movie_obj != None:
#     movie_obj.rate = 9.9
#     movie_obj.country = "IRI"
#     sessionLocal.commit()
    
    
movie_obj = sessionLocal.query(movie_info).filter_by(title="Inception").first()
if movie_obj != None:
    sessionLocal.delete(movie_obj)
    sessionLocal.commit()        
    