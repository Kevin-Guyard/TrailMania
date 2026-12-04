class DomainMissingParameterError(Exception):
    def __init__(self, parameter_name: str) -> None:
        super().__init__(parameter_name)
        self.parameter_name: str = parameter_name


class DomainUnexpectedParameterError(Exception):
    def __init__(self, parameter_name: str) -> None:
        super().__init__(parameter_name)
        self.parameter_name: str = parameter_name


class DomainOutOfRangeError(Exception):
    def __init__(
        self,
        parameter_name: str,
        accepted_range: tuple[float, float],
        value: float,
    ) -> None:
        super().__init__(parameter_name, accepted_range, value)
        self.parameter_name: str = parameter_name
        self.accepted_range: tuple[float, float] = accepted_range
        self.value: float = value


class DomainInvalidHrOrderError(Exception):
    pass


class DomainNonNaiveDatetimeError(Exception):
    def __init__(self, parameter_name: str) -> None:
        super().__init__(parameter_name)
        self.parameter_name: str = parameter_name


class DomainFutureDatetimeError(Exception):
    def __init__(self, parameter_name: str) -> None:
        super().__init__(parameter_name)
        self.parameter_name: str = parameter_name


class DomainNoEffortSegmentProvidedError(Exception):
    pass
