#!/usr/bin/env python
# -*- coding: utf-8 -*-
#
# @Author: José Sánchez-Gallego (gallegoj@uw.edu)
# @Date: 2026-12-17
# @Filename: ln2_pressure.py
# @License: BSD 3-clause (http://www.opensource.org/licenses/BSD-3-Clause)


import asyncudp


__all__ = ["read_ln2_pressure"]


LCN_PRESSURE_DEFAULT_HOST = "10.8.38.61"


async def read_ln2_pressure(host: str | None = None, port: int = 1025):
    """Read the LN2 pressure from the Adam 6017-D device."""

    host = host or LCN_PRESSURE_DEFAULT_HOST

    sock = await asyncudp.create_socket(remote_addr=(host, port))
    sock.sendto(b"#01\r")
    data, _ = await sock.recvfrom()
    sock.close()

    # The ADAM returns the current in all 8 analog inputs as mA in the format
    # >-10.000-10.000-10.000-10.000-10.000-10.000-10.000+11.203-10.000
    # The range is 4-20 mA, which corresponds to 0-100 PSI.

    curr = float(data[50:57])
    psi = (curr - 4) * 100 / 16

    return psi
