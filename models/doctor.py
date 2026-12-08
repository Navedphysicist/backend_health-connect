from sqlalchemy import Column, Integer, String, Boolean, JSON
from sqlalchemy.orm import relationship
from database import Base


class DbDoctor(Base):
    __tablename__ = "doctors"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    about = Column(String)
    address = Column(JSON)
    available = Column(Boolean, default=True)
    degree = Column(String)
    experience = Column(String)
    fees = Column(Integer)
    image = Column(String)
    speciality = Column(JSON)

    # Relationships
    appointments = relationship("DbAppointment", back_populates="doctor")
