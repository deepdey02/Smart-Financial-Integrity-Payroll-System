event_queue = []

def publish_event(event):
    event_queue.append(event)

def consume_events(handler):
    while event_queue:
        event = event_queue.pop(0)
        handler(event)