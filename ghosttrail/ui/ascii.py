from __future__ import annotations

from enum import Enum


class Banner(str, Enum):
    STARTUP = "startup"
    SCAN = "scan"
    REPORT = "report"
    WARNING = "warning"
    COMPLETE = "complete"


BANNERS: dict[Banner, str] = {
    Banner.STARTUP: r"""
      .-- ghosttrail ------------------------------------------------.
      | authorized trace simulator | detection-readiness console     |
      '----[scope]----[signals]----[timeline]----[report]------------'
    """,
    Banner.SCAN: r"""
        scope radar
            .-''''-.
         .-'  .--.  '-.       signal sweep: declared actions only
        /   .'    '.   \      no live probing | no exploitation
        |  |  ()    |  |
        \   '.    .'   /
         '-.  '--'  .-'
            '-....-'
    """,
    Banner.REPORT: r"""
        evidence flow
        [plan] -> [timeline] -> [detection hints] -> [report]
             \_____________________________________________/
                         stakeholder-ready package
    """,
    Banner.WARNING: r"""
        authorization gate
        +-------------------+
        | scope missing (?) |
        +---------+---------+
                  |
             stop and verify
    """,
    Banner.COMPLETE: r"""
        trace sealed
        [authorized plan] ===== [simulated signals] ===== [report ready]
    """,
}


def get_banner(kind: Banner) -> str:
    return "\n".join(line.rstrip() for line in BANNERS[kind].strip("\n").splitlines())
