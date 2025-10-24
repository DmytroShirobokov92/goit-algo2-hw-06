# task_2.py
import json
import time
import argparse
from datasketch import HyperLogLog, HyperLogLogPlusPlus

def process(path: str, p: int):
    t0 = time.perf_counter()
    exact_set = set()
    hll = HyperLogLog(p=p)
    hllpp = HyperLogLogPlusPlus(p=p)

    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            s = line.strip()
            if not s:
                continue
            try:
                rec = json.loads(s)
            except json.JSONDecodeError:
                continue
            ip = rec.get("remote_addr")
            if ip:
                exact_set.add(ip)
                b = ip.encode("utf-8")
                hll.update(b)
                hllpp.update(b)

    ingest = time.perf_counter() - t0

    t = time.perf_counter(); exact = float(len(exact_set)); t_exact = ingest + (time.perf_counter() - t)
    t = time.perf_counter(); approx_hll = float(hll.count()); t_hll = ingest + (time.perf_counter() - t)
    t = time.perf_counter(); approx_hllpp = float(hllpp.count()); t_hllpp = ingest + (time.perf_counter() - t)

    err_hll = (abs(approx_hll - exact) / exact * 100.0) if exact else 0.0
    err_hllpp = (abs(approx_hllpp - exact) / exact * 100.0) if exact else 0.0

    return {
        "exact": exact,
        "hll": approx_hll,
        "hllpp": approx_hllpp,
        "t_exact": t_exact,
        "t_hll": t_hll,
        "t_hllpp": t_hllpp,
        "err_hll": err_hll,
        "err_hllpp": err_hllpp,
    }

def print_table(m):
    print("\nРезультати порівняння:")
    print(f"{'':33s}{'Точний':>12s}{'HLL':>12s}{'HLL++':>12s}")
    print(f"{'Унікальні елементи':33s}{int(m['exact']):12d}{m['hll']:12.3f}{m['hllpp']:12.3f}")
    print(f"{'Час виконання (сек.)':33s}{m['t_exact']:12.6f}{m['t_hll']:12.6f}{m['t_hllpp']:12.6f}")
    print(f"{'Відносна похибка (%)':33s}{'':12s}{m['err_hll']:12.3f}{m['err_hllpp']:12.3f}")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--log", required=True)
    ap.add_argument("--p", type=int, default=14)
    args = ap.parse_args()

    metrics = process(args.log, args.p)
    print_table(metrics)

if __name__ == "__main__":
    main()
