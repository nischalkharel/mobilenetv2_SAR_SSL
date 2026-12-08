# label-equivalent of the fine-tuned gain (log-linear interpolation between measured label amounts) and gap shares
import math
# rounded 3-repeat means re-derived in rederive_out.txt (ATRNet-STAR test, fine-tuned)
rand = {"S": (23.3, 46.6, 73.5), "F": (24.1, 47.4, 74.4)}
bri = {"S": (26.1, 48.7, 73.9), "F": (25.9, 47.8, 73.9)}
indom = (34.7, 56.7, 77.8); nolab = (652, 1961, 6542)
for p in "SF":
    f = (bri[p][0] - rand[p][0]) / (rand[p][1] - rand[p][0])
    mult = (nolab[1] / nolab[0]) ** f
    print(p, "1 %% labels: brightness %.1f equals random crops at %.2fx the labels = about %d extra labeled chips of %d" % (bri[p][0], mult, round(nolab[0] * (mult - 1)), nolab[0]))
    f3 = (bri[p][1] - rand[p][1]) / (rand[p][2] - rand[p][1])
    m3 = (nolab[2] / nolab[1]) ** f3
    print(p, "3 %% labels: equals random at %.2fx labels = about %d extra chips of %d" % (m3, round(nolab[1] * (m3 - 1)), nolab[1]))
    print(p, "fine-tuned share of gap to SSL on ATRNet-STAR closed at 1/3/10 %%:", [round(100 * (bri[p][i] - rand[p][i]) / (indom[i] - rand[p][i])) for i in range(3)])
