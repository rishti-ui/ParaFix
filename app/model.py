from sqlalchemy import (
    Column,Integer,String,Text,Boolean,DateTime,ForeignKey,UniqueConstraint,CheckConstraint,Index
)
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.database import Base

# 1. USER TABLE

class User(Base):
    __tablename__ = "users"

    user_id = Column(Integer, primary_key=True, index=True)

    full_name = Column(String(100), nullable=False)
    email = Column(String(255), unique=True, nullable=False, index=True)
    phone = Column(String(20), unique=True, nullable=True)

    password_hash = Column(String(255), nullable=False)

    role = Column(String(20), default="resident", nullable=False)
    account_status = Column(String(20), default="active", nullable=False)

    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False
    )

    # Relationships
    complaints = relationship("Complaint", back_populates="resident")
    complaint_history = relationship("ComplaintHistory", back_populates="changed_by_user")
    votes = relationship("Vote", back_populates="user")
    moderator_areas = relationship("ModeratorArea", back_populates="moderator")

    __table_args__ = (
        CheckConstraint(
            "role IN ('resident', 'moderator', 'admin')",
            name="check_user_role"
        ),
        CheckConstraint(
            "account_status IN ('active', 'suspended')",
            name="check_account_status"
        ),
    )


# ==========================================
# 2. AREA TABLE
# ==========================================

class Area(Base):
    __tablename__ = "areas"

    area_id = Column(Integer, primary_key=True, index=True)

    area_name = Column(String(100), nullable=False)
    city = Column(String(100), nullable=False)
    district = Column(String(100), nullable=False)

    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)

    # Relationships
    complaints = relationship("Complaint", back_populates="area")
    moderator_assignments = relationship("ModeratorArea", back_populates="area")

    __table_args__ = (
        UniqueConstraint(
            "area_name",
            "city",
            "district",
            name="unique_area_location"
        ),
    )


# ==========================================
# 3. CATEGORY TABLE
# ==========================================

class Category(Base):
    __tablename__ = "categories"

    category_id = Column(Integer, primary_key=True, index=True)

    category_name = Column(String(100), unique=True, nullable=False)
    description = Column(Text, nullable=True)

    is_active = Column(Boolean, default=True, nullable=False)

    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)

    # Relationships
    complaints = relationship("Complaint", back_populates="category")


# Prevent duplicate category names regardless of capitalization
Index(
    "unique_category_name_lower",
    func.lower(Category.category_name),
    unique=True
)


# ==========================================
# 4. COMPLAINT TABLE
# ==========================================

class Complaint(Base):
    __tablename__ = "complaints"

    complaint_id = Column(Integer, primary_key=True, index=True)

    user_id = Column(Integer, ForeignKey("users.user_id", ondelete="RESTRICT"), nullable=False)
    category_id = Column(Integer, ForeignKey("categories.category_id", ondelete="RESTRICT"), nullable=False)
    area_id = Column(Integer, ForeignKey("areas.area_id", ondelete="RESTRICT"), nullable=False)

    title = Column(String(200), nullable=False)
    description = Column(Text, nullable=False)
    location_details = Column(String(255), nullable=False)

    status = Column(String(30), default="Submitted", nullable=False)
    priority = Column(String(20), default="Medium", nullable=False)

    rejection_reason = Column(Text, nullable=True)

    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False
    )

    # Relationships
    resident = relationship("User", back_populates="complaints")
    category = relationship("Category", back_populates="complaints")
    area = relationship("Area", back_populates="complaints")

    history = relationship("ComplaintHistory", back_populates="complaint")
    media = relationship("ComplaintMedia", back_populates="complaint")
    votes = relationship("Vote", back_populates="complaint")

    __table_args__ = (
        CheckConstraint(
            "status IN ('Submitted', 'Under Review', 'Verified', "
            "'In Progress', 'Resolved', 'Rejected', 'Closed', "
            "'Merged', 'Withdrawn')",
            name="check_complaint_status"
        ),
        CheckConstraint(
            "priority IN ('Low', 'Medium', 'High', 'Critical')",
            name="check_complaint_priority"
        ),
        CheckConstraint(
            "status != 'Rejected' OR rejection_reason IS NOT NULL",
            name="check_rejection_reason"
        ),
    )


# ==========================================
# 5. COMPLAINT HISTORY TABLE
# ==========================================

class ComplaintHistory(Base):
    __tablename__ = "complaint_history"

    history_id = Column(Integer, primary_key=True, index=True)

    complaint_id = Column(
        Integer,
        ForeignKey("complaints.complaint_id", ondelete="RESTRICT"),
        nullable=False
    )

    changed_by = Column(
        Integer,
        ForeignKey("users.user_id", ondelete="RESTRICT"),
        nullable=False
    )

    field_changed = Column(String(50), nullable=False)

    old_value = Column(Text, nullable=True)
    new_value = Column(Text, nullable=True)

    note = Column(Text, nullable=True)

    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)

    # Relationships
    complaint = relationship("Complaint", back_populates="history")
    changed_by_user = relationship("User", back_populates="complaint_history")


# ==========================================
# 6. COMPLAINT MEDIA TABLE
# ==========================================

class ComplaintMedia(Base):
    __tablename__ = "complaint_media"

    media_id = Column(Integer, primary_key=True, index=True)

    complaint_id = Column(
        Integer,
        ForeignKey("complaints.complaint_id", ondelete="RESTRICT"),
        nullable=False
    )

    file_path = Column(String(500), nullable=False)

    uploaded_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)

    # Relationships
    complaint = relationship("Complaint", back_populates="media")


# ==========================================
# 7. VOTE TABLE
# ==========================================

class Vote(Base):
    __tablename__ = "votes"

    vote_id = Column(Integer, primary_key=True, index=True)

    user_id = Column(
        Integer,
        ForeignKey("users.user_id", ondelete="RESTRICT"),
        nullable=False
    )

    complaint_id = Column(
        Integer,
        ForeignKey("complaints.complaint_id", ondelete="RESTRICT"),
        nullable=False
    )

    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)

    # Relationships
    user = relationship("User", back_populates="votes")
    complaint = relationship("Complaint", back_populates="votes")

    __table_args__ = (
        UniqueConstraint(
            "user_id",
            "complaint_id",
            name="unique_user_complaint_vote"
        ),
    )


# ==========================================
# 8. MODERATOR AREA TABLE
# ==========================================

class ModeratorArea(Base):
    __tablename__ = "moderator_areas"

    assignment_id = Column(Integer, primary_key=True, index=True)

    moderator_id = Column(
        Integer,
        ForeignKey("users.user_id", ondelete="RESTRICT"),
        nullable=False
    )

    area_id = Column(
        Integer,
        ForeignKey("areas.area_id", ondelete="RESTRICT"),
        nullable=False
    )

    assigned_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)

    # Relationships
    moderator = relationship("User", back_populates="moderator_areas")
    area = relationship("Area", back_populates="moderator_assignments")

    __table_args__ = (
        UniqueConstraint(
            "moderator_id",
            "area_id",
            name="unique_moderator_area"
        ),
    )
