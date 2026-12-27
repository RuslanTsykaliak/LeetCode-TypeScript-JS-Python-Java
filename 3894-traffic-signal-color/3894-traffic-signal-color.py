class Solution:
    def trafficSignal(self, timer: int) -> str:
        # we have four coditions for a timer.
        # we can try to just write if-else statements

        if timer == 0:
            return "Green"
        elif timer == 30:
            return "Orange"
        elif 30 < timer and timer <= 90:
            return "Red"
        else:
            return "Invalid"
