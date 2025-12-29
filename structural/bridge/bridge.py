# Паттерн Мост (Bridge)

class Device:
    def __init__(self):
        self._power = False
        self._volume = 50

    def is_enabled(self):
        return self._power

    def enable(self):
        self._power = True
        return "Enabled"

    def disable(self):
        self._power = False
        return "Disabled"

    def get_volume(self):
        return self._volume

    def set_volume(self, percent):
        self._volume = percent

class TV(Device):
    def __str__(self):
        return "TV"

class Radio(Device):
    def __str__(self):
        return "Radio"

class RemoteControl:
    def __init__(self, device):
        self._device = device

    def toggle_power(self):
        if self._device.is_enabled():
            return self._device.disable()
        else:
            return self._device.enable()

    def volume_down(self):
        volume = self._device.get_volume()
        self._device.set_volume(max(0, volume - 10))
        return f"Volume: {self._device.get_volume()}%"

    def volume_up(self):
        volume = self._device.get_volume()
        self._device.set_volume(min(100, volume + 10))
        return f"Volume: {self._device.get_volume()}%"

class AdvancedRemoteControl(RemoteControl):
    def mute(self):
        self._device.set_volume(0)
        return "Muted"

if __name__ == "__main__":
    tv = TV()
    radio = Radio()
    
    tv_remote = RemoteControl(tv)
    radio_remote = AdvancedRemoteControl(radio)

    print("TV:")
    print(f"  {tv_remote.toggle_power()}")
    print(f"  {tv_remote.volume_up()}")

    print("\nRadio:")
    print(f"  {radio_remote.toggle_power()}")
    print(f"  {radio_remote.mute()}")
