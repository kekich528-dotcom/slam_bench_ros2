import argparse, csv, math

def read_csv(path):
    out = []
    with open(path, newline='') as f:
        r = csv.DictReader(f)
        for row in r:
            out.append((float(row['t']), float(row['x']), float(row['y'])))
    return out

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--gt', required=True)
    ap.add_argument('--est', required=True)
    args = ap.parse_args()
    gt = read_csv(args.gt)
    est = read_csv(args.est)

    def nearest(g, t):
        return min(g, key=lambda s: abs(s[0]-t))

    sq = []
    for t,x,y in est:
        _, gx, gy = nearest(gt, t)
        d = math.hypot(x-gx, y-gy)
        sq.append(d*d)
    rmse = math.sqrt(sum(sq)/len(sq)) if sq else 0.0
    print(f"APE_RMSE={rmse:.4f} m  (N={len(sq)})")

if __name__ == "__main__":
    main()
