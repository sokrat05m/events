from enum import Enum


class OrderStatus(Enum):
    NEW = "NEW"
    IN_PROCESS = "IN_PROCESS"
    SHIPPING = "SHIPPING"
    SUCCEEDED = "SUCCEEDED"
