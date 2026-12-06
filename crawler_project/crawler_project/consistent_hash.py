import hashlib
import bisect


class ConsistentHash:

    def __init__(self, workers, virtual_nodes=100):
        self.virtual_nodes = virtual_nodes
        self.ring = []
        self.ring_map = {}

        for worker in workers:
            self.add_worker(worker)

    def _hash(self, value):
        return int(
            hashlib.sha256(value.encode("utf-8")).hexdigest(),
            16
        )

    def add_worker(self, worker):
        for i in range(self.virtual_nodes):
            virtual_node = f"{worker}-{i}"
            position = self._hash(virtual_node)

            self.ring.append(position)
            self.ring_map[position] = worker

        self.ring.sort()

    def get_worker(self, key):
        if not self.ring:
            raise ValueError("No workers available")

        position = self._hash(key)

        index = bisect.bisect_left(self.ring, position)

        if index == len(self.ring):
            index = 0

        return self.ring_map[self.ring[index]]

    def remove_worker(self, worker):
        positions_to_remove = [
            position
            for position, owner in self.ring_map.items()
            if owner == worker
        ]

        for position in positions_to_remove:
            del self.ring_map[position]

        positions_to_remove = set(positions_to_remove)

        self.ring = [
            position
            for position in self.ring
            if position not in positions_to_remove
        ]