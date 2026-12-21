import js

_active_timers = []
_active_irqs = []
_irq_gen = 0


class Pin:
    IN = 0
    OUT = 1
    PULL_UP = 1
    IRQ_RISING = 1
    IRQ_FALLING = 2

    def __init__(self, pin_id, mode=OUT, pull=None):
        self.pin_id = pin_id
        self.mode = mode
        self.pull = pull

    def value(self):
        el = js.document.getElementById(f"btn-{self.pin_id}")
        if el is None:
            return 0
        return 1 if el.dataset.pressed == "1" else 0

    def irq(self, handler=None, trigger=IRQ_RISING):
        el = js.document.getElementById(f"btn-{self.pin_id}")
        if el is None or handler is None:
            return
        if trigger & Pin.IRQ_RISING:
            gen = _irq_gen

            def _listener(_event):
                if gen == _irq_gen:
                    handler(self)

            el.addEventListener("click", _listener)
            _active_irqs.append((el, "click", _listener))


class Timer:
    ONE_SHOT = 0
    PERIODIC = 1

    def __init__(self, timer_id=-1):
        self.timer_id = timer_id
        self._handle = None
        self._mode = None

    def init(self, period=100, mode=PERIODIC, callback=None):
        self.deinit()
        if callback is None:
            return
        self._mode = mode

        def _invoke():
            callback(self)

        if mode == Timer.ONE_SHOT:
            self._handle = js.setTimeout(_invoke, int(period))
        else:
            self._handle = js.setInterval(_invoke, int(period))
        _active_timers.append((self._handle, mode))

    def deinit(self):
        if self._handle is None:
            return
        if self._mode == Timer.ONE_SHOT:
            js.clearTimeout(self._handle)
        else:
            js.clearInterval(self._handle)
        self._handle = None


def reset_timers():
    global _irq_gen
    _irq_gen += 1
    while _active_timers:
        handle, mode = _active_timers.pop()
        if mode == Timer.ONE_SHOT:
            js.clearTimeout(handle)
        else:
            js.clearInterval(handle)
    while _active_irqs:
        el, event_name, listener = _active_irqs.pop()
        el.removeEventListener(event_name, listener)
