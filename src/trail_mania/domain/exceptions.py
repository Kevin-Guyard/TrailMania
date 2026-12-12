class DomainNotPersistedError(Exception):
    def __init__(self, parameter_name: str) -> None:
        super().__init__(parameter_name)
        self.parameter_name: str = parameter_name


class DomainInvalidEnumConversionError(Exception):
    def __init__(self, enum_name: str, value: object) -> None:
        super().__init__(enum_name, value)
        self.enum_name: str = enum_name
        self.value: object = value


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


class DomainInvalidDecimalError(Exception):
    def __init__(
        self,
        parameter_name: str,
        n_accepted_decimals: int,
        value: float,
    ) -> None:
        super().__init__(parameter_name, n_accepted_decimals, value)
        self.parameter_name: str = parameter_name
        self.n_accepted_decimals: int = n_accepted_decimals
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
