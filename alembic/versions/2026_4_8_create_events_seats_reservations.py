
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

# revision identifiers, used by Alembic.
revision = "create_events_seats_reservations"
down_revision = None
branch_labels = None
depends_on = None

seat_status_enum = postgresql.ENUM("available", "locked", "sold", name="seatstatus", create_type=False)

def upgrade():
    # create enum type
    seat_status_enum.create(op.get_bind(), checkfirst=True)

    # events table
    op.create_table(
        "events",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("name", sa.String(), nullable=False),
        sa.Column("date", sa.DateTime(), nullable=False),
    )

    # seats table
    op.create_table(
        "seats",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("event_id", sa.Integer(), sa.ForeignKey("events.id"), nullable=False),
        sa.Column("seat_number", sa.String(), nullable=False),
        sa.Column("price", sa.Numeric(10, 2), nullable=False),
        sa.Column("status", seat_status_enum, nullable=False, server_default="available"),
    )

    # reservations table
    op.create_table(
        "reservations",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("seat_id", sa.Integer(), sa.ForeignKey("seats.id"), nullable=False, unique=True),
        sa.Column("user_id", sa.Integer(), nullable=False),
        sa.Column("created_at", sa.DateTime(), server_default=sa.text("now()")),
        sa.Column("expires_at", sa.DateTime(), nullable=False),
    )

def downgrade():
    op.drop_table("reservations")
    op.drop_table("seats")
    op.drop_table("events")
    seat_status_enum.drop(op.get_bind(), checkfirst=True)
