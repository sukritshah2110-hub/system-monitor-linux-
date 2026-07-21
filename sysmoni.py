#!/usr/bin/env python3

# import psutil
# import time
# from rich.live import Live
# from rich.panel import Panel
# from rich.console import Console
# from rich.layout import Layout
# from rich.align import Align
# from rich.table import Table
# from rich import box


# console = Console()


# def cpu():  # cpu block
#     cpu_per = psutil.cpu_percent(interval=0.2)
#     core = psutil.cpu_count()
#     panel = Panel(
#         Align.center(f"CPU Used: {cpu_per}%\nCore count:{core}",vertical="middle"),
#         title="%CPU",
#         style="bold green on black",
#         border_style="green",
#         box=box.ASCII_DOUBLE_HEAD
#     )
#     return panel


# def ram():  # ram block
#     ram_used = psutil.virtual_memory().percent
#     ram_total = psutil.virtual_memory().total / (1024 ** 3)  # in GB
#     ram_free = psutil.virtual_memory().available / (1024 ** 3)
#     panel = Panel(
#         Align.center(f"RAM used %: {ram_used}\nTotal: {ram_total:.2f} GB\nFree: {ram_free:.2f} GB",vertical="middle"),
#         title="RAM",
#         style="bold green on black",
#         border_style="green",
#         box=box.ASCII_DOUBLE_HEAD
#     )
#     return panel


# def network():  # network block
#     recv = psutil.net_io_counters().bytes_recv
#     sent = psutil.net_io_counters().bytes_sent
#     recv_gb = recv / (1024 ** 3)
#     sent_gb = sent / (1024 ** 3)
 
#     conect= psutil.net_connections()
#     ssh = any(conn.laddr and conn.laddr.port == 22 and conn.status == psutil.CONN_LISTEN for conn in conect)
#     apache = any(conn.laddr and conn.laddr.port == 80 and conn.status == psutil.CONN_LISTEN for conn in conect)
    
#     panel = Panel(
#         Align.center(f"bytes received: {recv_gb:.2f} GB\nbytes sent: {sent_gb:.2f} GB\nSSH:{ssh}\nAPACHE:{apache}",vertical="middle"),
#         title="network",
#         style="bold green on black",
#         border_style="green",
#         box=box.ASCII_DOUBLE_HEAD
#     )
#     return panel


# def loadavg():  # load average block, below cpu
#     one, five, fifteen = psutil.getloadavg()

#     if one<=2 and five<=2 and fifteen<=2:
#         status = "low load"
#     elif 2<one<=4 and 2<five<=4 and 2<fifteen<=4:
#           status = "moderate load"
#     else :
#         status = "high load"

#     panel = Panel( 
#         Align.center(f"1m: {one:.2f}\n5m: {five:.2f}\n15m: {fifteen:.2f}",vertical="middle"),
#         title="load avg",
#         style="bold green on black",
#         border_style="green",
#         box=box.ASCII_DOUBLE_HEAD
#     )
#     return panel


# def disk():  # disk usage block, below ram
#     disk_used = psutil.disk_usage("/").percent
#     disk_total = psutil.disk_usage("/").total / (1024 ** 3)  # in GB
#     disk_free = psutil.disk_usage("/").free / (1024 ** 3)
#     panel = Panel(
#         Align.center(f"Disk used %: {disk_used}\nTotal: {disk_total:.2f} GB\nFree: {disk_free:.2f} GB",vertical="middle"),
#         title="disk",
#         style="bold green on black",
#         border_style="green",
#         box=box.ASCII_DOUBLE_HEAD
#     )
#     return panel


# def uptime_temp():  # uptime + temp block, below network
#     uptime_secs = int(time.time() - psutil.boot_time())
#     hrs, rem = divmod(uptime_secs, 3600)
#     mins, _ = divmod(rem, 60)
#     uptime_str = f"{hrs}h {mins}m"

#     if hrs > 3:
#         uptime_str = f"[red]{uptime_str}[/red]"
#         status = "uptime: high"
#     else:
#         uptime_str = f"[green]{uptime_str}[/green]"
#         status = "uptime: low"

#     temp_str = "N/A"
#     try:
#         temps = psutil.sensors_temperatures()
#         if temps:
#             # grab the first available sensor reading
#             first_group = next(iter(temps.values()))
#             if first_group:
#                 temp_str = f"{first_group[0].current:.1f}°C"
#     except AttributeError:
#         pass  # sensors_temperatures() isn't available on this OS

#     panel = Panel(
#         Align.center(f"uptime: {uptime_str}\n{status}\ntemp: {temp_str}",vertical="middle"),
#         title="uptime/temp",
#         style="bold green on black",
#         border_style="green",
#         box=box.ASCII_DOUBLE_HEAD
#     )
#     return panel


# def process_table():  # process block, full width at the bottom
#     table = Table(title="Processes")
#     table.box = box.ASCII_DOUBLE_HEAD
#     table.border_style = "green"
#     table.add_column("PID")
#     table.add_column("Name")
#     table.add_column("CPU%")
#     table.add_column("MEM%")

#     procs = sorted(
#         psutil.process_iter(["pid", "name", "cpu_percent", "memory_percent"]),
#         key=lambda p: p.info["cpu_percent"] or 0,
#         reverse=True,
#     )[:10]

#     for p in procs:
#         table.add_row(
#             str(p.info["pid"]),
#             p.info["name"],
#             f"{p.info['cpu_percent']:.1f}",
#             f"{p.info['memory_percent']:.1f}",
#         )
#     return Panel(
#         table,style="green on black"
#     )


# layout = Layout()

# # split between header, body, process
# layout.split(
#     Layout(name="header", size=4),
#     Layout(name="body"),
#     Layout(name="process", size=12),
# )

# # 3 column split
# layout["body"].split_row(
#     Layout(name="left"),
#     Layout(name="center"),
#     Layout(name="right"),
# )

# layout["process"].split_row(
#     Layout(name="protable",ratio=2),
#     Layout(name="executive",ratio=3),
# )

# # each column split top/bottom
# layout["left"].split_column(
#     Layout(name="cpu"),
#     Layout(name="loadavg"),
# )
# layout["center"].split_column(
#     Layout(name="net"),
#     Layout(name="c4"),
# )
# layout["right"].split_column(
#     Layout(name="ram"),
#     Layout(name="c6"),
# )

# # header block info
# layout["header"].update(
#     Panel(Align.center("LINUX SYSTEM MANAGER,\n    SUKRIT SAH", vertical="middle"),
#           style="bold green on black", border_style="green", box=box.SQUARE_DOUBLE_HEAD)
# )
# layout["executive"].update(
#     Panel(
#         Align.center(f"summary will be here", vertical="middle"),
#         title="auto action",
#         style="bold green on black",
#         border_style="green",
#         box=box.ASCII_DOUBLE_HEAD
#     )
# )
# # prime cpu_percent so the first process-table read isn't all zeros
# for p in psutil.process_iter():
#     try:
#         p.cpu_percent(interval=None)
#     except (psutil.NoSuchProcess, psutil.AccessDenied):
#         pass

# # live update loop — target the LEAF names, not "left"/"center"/"right"
# with Live(layout, refresh_per_second=2, screen=True) as live:
#     while True:
#         layout["cpu"].update(cpu())
#         layout["loadavg"].update(loadavg())
#         layout["ram"].update(ram())
#         layout["c6"].update(disk())
#         layout["net"].update(network())
#         layout["c4"].update(uptime_temp())
#         layout["protable"].update(process_table())
#         live.update(layout)
#         time.sleep(0.2)

#! /usr/bin/env python3
import os

# file for backend configuration of the sysmoni

#!/usr/bin/env python3

import psutil
import time
from rich.live import Live
from rich.panel import Panel
from rich.console import Console
from rich.layout import Layout
from rich.align import Align
from rich.table import Table
from rich import box
import getpass
from rich.console import Group

console = Console()

def execute():
     username = getpass.getuser()
     date = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())
     cpu_per = psutil.cpu_percent(interval=0.2)
     if cpu_per > 80:
         cpu_status = "critical"
     elif cpu_per < 40:
         cpu_status = "healthy"
     else:
         cpu_status = "moderate"

     ram_used = psutil.virtual_memory().percent
     if ram_used > 85:
         ram_status = "critical"
     elif ram_used < 60:
         ram_status = "healthy"
     else:
         ram_status = "moderate"

     recv = psutil.net_io_counters().bytes_recv
     sent = psutil.net_io_counters().bytes_sent
     recv_kb = recv / (1024 ** 2)
     sent_kb = sent / (1024 ** 2)
     disk_free = psutil.disk_usage("/").free / (1024 ** 3)
     
     if recv_kb <= 100 or sent_kb <= 100:
         network_status = "IDLE"
     elif 100 < recv_kb < 5000 and 100 < sent_kb < 5000:
         network_status = "NORMAL" 
     else:
         network_status = "HEAVY"

     if disk_free < 5:
         disk_status = "critical"
     elif 5 <= disk_free < 10:
         disk_status = "warning"
     elif 20 > disk_free >= 10:
         disk_status = "moderate"
     else:
         disk_status = "healthy"

     return Panel(Group(
            Align.center(f"    User: {username}\nDate: {date}",vertical="top"),
            Align.center(f"\nCPU status:({cpu_status})\nRAM status:({ram_status})\nNetwork status:({network_status}\nDisk status:({disk_status})",vertical="middle")
            
            ),
                          
            title="System Summary",
            style="bold green on black",
            border_style="green",
            box=box.ASCII_DOUBLE_HEAD     


     )


def cpu():  # cpu block
    cpu_per = psutil.cpu_percent(interval=0.2)
    core = psutil.cpu_count()
    panel = Panel(
        Align.center(f"CPU Used: {cpu_per}%\nCore count:{core}",vertical="middle"),
        title="%CPU",
        style="bold green on black",
        border_style="green",
        box=box.ASCII_DOUBLE_HEAD
    )
    return panel


def ram():  # ram block
    ram_used = psutil.virtual_memory().percent
    ram_total = psutil.virtual_memory().total / (1024 ** 3)  # in GB
    ram_free = psutil.virtual_memory().available / (1024 ** 3)
    panel = Panel(
        Align.center(f"RAM used %: {ram_used}\nTotal: {ram_total:.2f} GB\nFree: {ram_free:.2f} GB",vertical="middle"),
        title="RAM",
        style="bold green on black",
        border_style="green",
        box=box.ASCII_DOUBLE_HEAD
    )
    return panel


def network():  # network block
    recv = psutil.net_io_counters().bytes_recv
    sent = psutil.net_io_counters().bytes_sent
    recv_kb = recv / (1024 ** 2)
    sent_kb = sent / (1024 ** 2)

    conect= psutil.net_connections()
    ssh = any(conn.laddr and conn.laddr.port == 22 and conn.status == psutil.CONN_LISTEN for conn in conect)
    apache = any(conn.laddr and conn.laddr.port == 80 and conn.status == psutil.CONN_LISTEN for conn in conect)

    panel = Panel(
        Align.center(f"bytes received: {recv_kb:.2f} KB/S\nbytes sent: {sent_kb:.2f} KB/S\nSSH:{ssh}\nAPACHE:{apache}",vertical="middle"),
        title="network",
        style="bold green on black",
        border_style="green",
        box=box.ASCII_DOUBLE_HEAD
    )
    return panel


def loadavg():  # load average block, below cpu
    one, five, fifteen = psutil.getloadavg()

    if one<=2 and five<=2 and fifteen<=2:
        status = "low load"
    elif 2<one<=4 and 2<five<=4 and 2<fifteen<=4:
          status = "moderate load"
    else :
        status = "high load"

    panel = Panel(
        Align.center(f"1m: {one:.2f}\n5m: {five:.2f}\n15m: {fifteen:.2f}",vertical="middle"),
        title="load avg",
        style="bold green on black",
        border_style="green",
        box=box.ASCII_DOUBLE_HEAD
    )
    return panel


def disk():  # disk usage block, below ram
    disk_used = psutil.disk_usage("/").percent
    disk_total = psutil.disk_usage("/").total / (1024 ** 3)  # in GB
    disk_free = psutil.disk_usage("/").free / (1024 ** 3)
    panel = Panel(
        Align.center(f"Disk used %: {disk_used}\nTotal: {disk_total:.2f} GB\nFree: {disk_free:.2f} GB",vertical="middle"),
        title="disk",
        style="bold green on black",
        border_style="green",
        box=box.ASCII_DOUBLE_HEAD
    )
    return panel


def uptime_temp():  # uptime + temp block, below network
    uptime_secs = int(time.time() - psutil.boot_time())
    hrs, rem = divmod(uptime_secs, 3600)
    mins, _ = divmod(rem, 60)
    uptime_str = f"{hrs}h {mins}m"

    if hrs > 3:
        uptime_str = f"[red]{uptime_str}[/red]"
        status = "uptime: high"
    else:
        uptime_str = f"[green]{uptime_str}[/green]"
        status = "uptime: low"

    temp_str = "N/A"
    try:
        temps = psutil.sensors_temperatures()
        if temps:
            # grab the first available sensor reading
            first_group = next(iter(temps.values()))
            if first_group:
                temp_str = f"{first_group[0].current:.1f}°C"
    except AttributeError:
        pass  # sensors_temperatures() isn't available on this OS

    panel = Panel(
        Align.center(f"uptime: {uptime_str}\n{status}\ntemp: {temp_str}",vertical="middle"),
        title="uptime/temp",
        style="bold green on black",
        border_style="green",
        box=box.ASCII_DOUBLE_HEAD
    )
    return panel


def process_table():  # process block, full width at the bottom
    table = Table(title="Processes")
    table.box = box.ASCII_DOUBLE_HEAD
    table.border_style = "green"
    table.add_column("PID")
    table.add_column("Name")
    table.add_column("CPU%")
    table.add_column("MEM%")

    procs = sorted(
        psutil.process_iter(["pid", "name", "cpu_percent", "memory_percent"]),
        key=lambda p: p.info["cpu_percent"] or 0,
        reverse=True,
    )[:10]

    for p in procs:
        table.add_row(
            str(p.info["pid"]),
            p.info["name"],
            f"{p.info['cpu_percent']:.1f}",
            f"{p.info['memory_percent']:.1f}",
        )
    return Panel(
        table,style="green on black"
    )


layout = Layout()

# split between header, body, process
layout.split(
    Layout(name="header", size=4),
    Layout(name="body"),
    Layout(name="process", size=12),
)

# 3 column split
layout["body"].split_row(
    Layout(name="left"),
    Layout(name="center"),
    Layout(name="right"),
)

layout["process"].split_row(
    Layout(name="protable",ratio=2),
    Layout(name="executive",ratio=3),
)

# each column split top/bottom
layout["left"].split_column(
    Layout(name="cpu"),
    Layout(name="loadavg"),
)
layout["center"].split_column(
    Layout(name="net"),
    Layout(name="c4"),
)
layout["right"].split_column(
    Layout(name="ram"),
    Layout(name="c6"),
)

# header block info
layout["header"].update(
    Panel(Align.center("LINUX SYSTEM MANAGER,\n    SUKRIT SAH", vertical="middle"),
          style="bold green on black", border_style="green", box=box.SQUARE_DOUBLE_HEAD)
)

# prime cpu_percent so the first process-table read isn't all zeros
for p in psutil.process_iter():
    try:
        p.cpu_percent(interval=None)
    except (psutil.NoSuchProcess, psutil.AccessDenied):
        pass

# live update loop — target the LEAF names, not "left"/"center"/"right"
with Live(layout, refresh_per_second=2, screen=True) as live:
    while True:
        layout["cpu"].update(cpu())
        layout["loadavg"].update(loadavg())
        layout["ram"].update(ram())
        layout["c6"].update(disk())
        layout["net"].update(network())
        layout["c4"].update(uptime_temp())
        layout["protable"].update(process_table())
        layout["executive"].update(execute())
        live.update(layout)
        time.sleep(0.2)