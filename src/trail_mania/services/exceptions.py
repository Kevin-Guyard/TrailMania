class WorkoutNotFound(Exception):
    def __init__(self, workout_id: int) -> None:
        super().__init__(workout_id)
        self.workout_id: int = workout_id


class WorkoutIsNotRunning(Exception):
    def __init__(self, workout_id: int) -> None:
        super().__init__(workout_id)
        self.workout_id: int = workout_id


class RunningSegmentNotFound(Exception):
    def __init__(self, running_segment_id: int) -> None:
        super().__init__(running_segment_id)
        self.running_segment_id: int = running_segment_id