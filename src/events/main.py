from src.events.application.event_handlers.order_created import OrderCreatedEventHandler
from src.events.application.operations.commands.create_order import CreateOrder
from src.events.domain.order.repository import OrderRepository
from src.events.infrastructure.event_bus.in_memory import InMemoryEventBus
from src.events.infrastructure.event_bus.registry import EventRegistry

order_repo = OrderRepository()
event_registry = EventRegistry()
event_registry.add_event_handler(event_handler=OrderCreatedEventHandler())
in_memory_event_bus = InMemoryEventBus(event_registry=event_registry)

interactor = CreateOrder(order_repo=order_repo, event_bus=in_memory_event_bus)
interactor.execute()
