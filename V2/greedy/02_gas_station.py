"""Gas Station

Along a circular route, station i gives you gas[i] units of fuel, and the
trip from that station to the next uses cost[i] units. You start with an
empty tank that can hold any amount. Return the zero-based station index
from which you can complete one clockwise lap, or -1 if you cannot. The
starting station is unique if a solution exists.

Track the fuel left after each leg. If you cannot finish a leg, every later
start up to that station would have had at most as much fuel for that leg.
Restart at the following station. If the total fuel covers the total cost,
the final candidate can complete the lap.
Time O(n). Extra space O(1).

>>> can_complete_circuit([2, 1, 4], [3, 2, 1])
2
>>> can_complete_circuit([1, 2], [2, 2])
-1
"""


def can_complete_circuit(gas: list[int], cost: list[int]) -> int:
    start_station = 0
    tank = 0
    total_balance = 0

    for station, (fuel, expense) in enumerate(zip(gas, cost)):
        balance = fuel - expense
        tank += balance
        total_balance += balance
        if tank < 0:
            start_station = station + 1
            tank = 0

    if total_balance < 0:
        return -1
    return start_station
