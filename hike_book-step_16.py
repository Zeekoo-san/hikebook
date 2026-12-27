# === Stage 16: Статусы записей ===
# Project: HikeBook
class HikeStatus:
    PLANNED = "planned"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    ABANDONED = "abandoned"


_TRANSITIONS = {
    HikeStatus.PLANNED: (HikeStatus.IN_PROGRESS, HikeStatus.ABANDONED),
    HikeStatus.IN_PROGRESS: (HikeStatus.COMPLETED, HikeStatus.ABANDONED),
    HikeStatus.COMPLETED: (),
    HikeStatus.ABANDONED: (),
}


def transition(hike_status, new_status):
    if hike_status not in _TRANSITIONS:
        raise ValueError(f"Invalid source status: {hike_status}")
    if new_status not in _TRANSITIONS[hike_status]:
        raise ValueError(f"Transition to {new_status} not allowed from {hike_status}")
    return new_status
