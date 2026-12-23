"""Rebuild William Shanks's 1873 value of arctan(1/239), wrong digits included, from four small slips.

Series: arctan(1/239) = sum (-1)^k (1/239^m)/m, m = 2k+1.
A 'power' slip adds c units at decimal place k to 1/239^m while it is being divided by 239^2.
A 'term'  slip adds c units at decimal place k to 1/239^m while it is being divided by m.
A 'sum'   slip adds c units at decimal place k to the final sum.
Note: the term slip can equally be written (249, -3, 628); the data cannot tell 83 from 249.
"""
SHANKS = """
004184076002074723864538214959285452741048065307631950827019
612887181778341422893273782605813622909454975450666444863756
052458394789311865058922128833092800846271962330773375947634
603318473414570331986015454814805992449830211460391253949527
607796881558881273397853346518045742548135867464475197910232
830977002064652827634653296910481838654356078919591451232220
944636862766155208316796426465746551103251034352628244512693
556704996844452479043317728393070863140193869519503705864107
708558554045223553881423767708365156918252702002293089544950
043585440934496440142418724950922838623954553335651649421220
068523882194006458492931323886734676488918731816828302121101
3789711546961918469218237339030468204140799856684
"""
SHANKS = "".join(SHANKS.split())
SLIPS = [(31, 9, 586, "power"), (83, 1, 628, "term"), (107, 36, 665, "power"), (0, 2, 688, "sum")]
W = 780


def rebuild(slips):
    add = lambda kind, m: sum(c * 10 ** (W - k) for mm, c, k, t in slips if t == kind and mm == m)
    p, total, sign, m = 10**W // 239, 0, 1, 1
    while p:
        total += sign * ((p + add("term", m)) // m)
        p = (p + add("power", m)) // 239**2
        sign, m = -sign, m + 2
    return str(total + add("sum", 0)).zfill(W)[:709]


if __name__ == "__main__":
    assert len(SHANKS) == 709
    for n in range(len(SLIPS) + 1):
        bad = [i + 1 for i, (a, b) in enumerate(zip(rebuild(SLIPS[:n]), SHANKS)) if a != b]
        print(n, "slips: first wrong place", bad[0], "| wrong digits", len(bad))
