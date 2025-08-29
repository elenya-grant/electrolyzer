# this file will contain the cluster class
import numpy as np
from attrs import field, define

from electrolyzer.tools.type_dec import FromDictMixin


@define
class Cluster(FromDictMixin):

    # --- FEEDBACK RELATED --- #
    # [s] 10 minute base turn on delay, for large time steps
    base_turn_on_delay: float = 600

    # 10 minute startup procedure
    cluster_on: bool = field(init=False, default=False)
    cluster_waiting: bool = field(init=False, default=False)

    # keep track of when the stack was last turned on
    turn_on_time: float = field(init=False)

    # keep track of when the stack was last turned off
    turn_off_time: float = field(init=False)

    # wait time for partial startup procedure (set in __attrs_post_init)
    wait_time: float = field(init=False)

    # [s] total time of simulation
    time: float = field(init=False, default=0)

    # number of times the stack has been turned off
    cycle_count: int = field(init=False, default=0)

    # [s] 10 minute time delay for PEM electrolyzer startup procedure
    turn_on_delay: float = field(init=False)

    def update_status(self):
        # Change the cluster to be truly on if it has waited long enough
        if self.cluster_on:
            return

        if self.cluster_waiting:
            if (self.turn_on_time + self.wait_time) <= self.time:
                self.cluster_waiting = False
                self.cluster_on = True

    def turn_cluster_off(self):
        if self.cluster_on or self.cluster_waiting:
            # record turn off time to adjust waiting period
            self.turn_off_time = self.time
            self.cluster_on = False
            self.cluster_waiting = False
            self.cycle_count += 1
            # self.cluster_state = 0

            # adjust waiting period
            self.wait_time = np.max(
                [0, self.wait_time - (self.turn_off_time - self.turn_on_time)]
            )

    def turn_cluster_on(self):
        if self.cluster_on:
            return

        if not self.cluster_waiting:
            self.turn_on_time = self.time

        # record turn on time to adjust waiting period
        self.cluster_waiting = True

        # adjust waiting period
        self.wait_time = np.min(
            [
                self.wait_time + (self.turn_on_time - self.turn_off_time),
                self.turn_on_delay,
            ]
        )

    def run_open_loop(self):
        pass

    def run_feedback(self):
        pass
