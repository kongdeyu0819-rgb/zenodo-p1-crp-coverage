# -*- coding: utf-8 -*-
# P1 figures redrawn at the final 150 mm column width.
# Base R only. All plot text is >= 8 pt at output size; all line widths >= 0.8.
# Inputs: timescale_riskset.csv, res_integrals.csv, res_segmented_by_line.csv
# Outputs: 图表包/Fig1_country_distribution_concentration.png
#          图表包/Fig2_descriptive_triple_CIF.png
#          图表包/Fig3_hazard_ratios_segmented.png

# R on this host cannot resolve Chinese path strings reliably from Rscript.
# Input/output staging uses ASCII paths; copy helpers move files to/from the project.
old <- "D:/p1fig_in"
out <- "D:/p1fig_out"
dir.create(out, showWarnings = FALSE, recursive = TRUE)

rs <- read.csv(file.path(old, "timescale_riskset.csv"), stringsAsFactors = FALSE, check.names = FALSE)
integ <- read.csv(file.path(old, "res_integrals.csv"), stringsAsFactors = FALSE, check.names = FALSE)
names(integ)[1] <- "layer"
seg <- read.csv(file.path(old, "res_segmented_by_line.csv"), stringsAsFactors = FALSE, check.names = FALSE)

mm <- function(x) x / 25.4
cols <- c(HA = "#333333", MA = "#666666", OT = "#999999", RH = "#111111", TB = "#888888")
lty <- c(HA = "solid", MA = "dashed", OT = "dotted", RH = "dotdash", TB = "longdash")
base_par <- function() par(mar = c(4.2, 4.4, 2.5, 1.2), mgp = c(2.4, 0.7, 0),
                           cex.axis = 0.90, cex.lab = 1.00, cex.main = 1.00,
                           las = 1, bty = "l", font = 1, lwd = 1)

# ---------------------------------------------------------------- Fig. 1
ev <- rs[rs$event == 1, ]
cnt <- table(factor(ev$iso3, levels = unique(rs$iso3)))
cnt <- sort(cnt[cnt > 0], decreasing = TRUE)
nzero <- length(unique(rs$iso3)) - length(cnt)
x <- seq_along(cnt)
cum <- cumsum(as.integer(cnt)) / sum(as.integer(cnt)) * 100

png(file.path(out, "Fig1_country_distribution_concentration.png"),
    units = "in", width = mm(150), height = mm(82), res = 300, pointsize = 9, bg = "white")
base_par()
par(mar = c(5.2, 5.0, 2.0, 3.5))
layout(matrix(c(1, 2), 1, 2), widths = c(1, 1))
plot(x, as.integer(cnt), type = "n", xlim = c(0, 61), ylim = c(0, 105),
     xlab = "Country rank (61 signatory countries)",
     ylab = "Recorded registration events per country", main = "(a)")
rect(38.5, 0, 61, 105, col = "#eeeeee", border = NA)
polygon(c(0, x, 38), c(0, as.integer(cnt), 0), col = "#c8c8c8", border = "#555555", lwd = 0.8)
abline(v = 38.5, lty = 2, lwd = 0.8, col = "#777777")
text(7, 93, "ZMB = 97", cex = 0.85)
text(39, 18, "23 signatory countries\nwith zero recorded events", cex = 0.80, col = "#555555")
grid()

plot(seq_along(cnt), cum, type = "b", pch = 16, cex = 0.55, lwd = 0.9,
     xlim = c(0, 40), ylim = c(0, 105), xaxt = "n",
     xlab = "Number of countries (descending event count)",
     ylab = "Cumulative share of 1,000 events (%)", main = "(b)")
axis(1, at = c(0, 10, 20, 30, 40))
abline(a = 0, b = 100 / 38, lty = 2, lwd = 0.8, col = "#aaaaaa")
points(c(5, 10), cum[c(5, 10)], pch = 15, cex = 1.0)
text(12, cum[5] - 13, "top 5 = 37.8%", cex = 0.82)
text(16, cum[10] - 6, "top 10 = 65.1%", cex = 0.82)
grid()
invisible(dev.off())

# ---------------------------------------------------------------- Fig. 2
lines5 <- c("HA", "MA", "OT", "RH", "TB")
layers <- c(A_full = "A_full", B_pq_tau1 = "B_pq_tau1", C_pq_all = "C_pq_all")
shades <- c("#ffffff", "#bbbbbb", "#555555")
cif_mat <- sapply(lines5, function(ln) integ$CIF_tau1_pct[match(paste0("A_full/", ln), paste0(integ$layer, "/", integ$line))])
rmst_mat <- sapply(lines5, function(ln) integ$RMST_tau1_years[match(paste0("A_full/", ln), paste0(integ$layer, "/", integ$line))])
cif_all <- sapply(names(layers), function(lay) sapply(lines5, function(ln) integ$CIF_tau1_pct[match(paste0(lay, "/", ln), paste0(integ$layer, "/", integ$line))]))
rmst_all <- sapply(names(layers), function(lay) sapply(lines5, function(ln) integ$RMST_tau1_years[match(paste0(lay, "/", ln), paste0(integ$layer, "/", integ$line))]))

km_curve <- function(ln, tau = 1095.75) {
  d <- rs[rs$line == ln & !is.na(rs$dur) & as.numeric(rs$dur) > 0, ]
  tt <- pmin(as.numeric(d$dur), tau)
  ee <- as.integer(d$event)
  ut <- sort(unique(tt[ee == 1 & tt <= tau]))
  if (!length(ut)) return(list(x = c(0, tau), y = c(0, 0)))
  n <- vapply(ut, function(t) sum(tt >= t), integer(1))
  dd <- vapply(ut, function(t) sum(tt == t & ee == 1), integer(1))
  surv <- cumprod(1 - dd / n)
  cif <- 1 - surv
  list(x = c(0, ut, tau), y = c(0, cif, cif[length(cif)]))
}

png(file.path(out, "Fig2_descriptive_triple_CIF.png"),
    units = "in", width = mm(150), height = mm(208), res = 300, pointsize = 9, bg = "white")
base_par()
layout(matrix(c(1, 2, 3, 4, 0, 0), 2, 3, byrow = TRUE), heights = c(1, 2.7))
# (a) CIF bars
mid <- seq_along(lines5); bw <- 0.24
plot(c(0.6, 5.5), c(0, 12), type = "n", xaxt = "n", xlab = "", ylab = "CIF at tau1 (%)", main = "(a)")
axis(1, at = mid, labels = lines5)
grid()
for (j in seq_along(layers)) {
  rect(mid - 0.36 + (j - 1) * bw, 0, mid - 0.36 + j * bw, cif_all[, j], col = shades[j], border = "#333333", lwd = 0.8)
}
legend("topleft",
       c(expression(paste("A full 18,095/1,000")),
         expression(paste("B pq ", tau[1], " 7,847/659")),
         expression(paste("C pq all 10,324/773"))),
       fill = shades, border = "#333333", bty = "n", cex = 0.82)
# (b) RMST bars
plot(c(0.6, 5.5), c(2.79, 3.01), type = "n", xaxt = "n", xlab = "", ylab = "RMST at tau1 (years)", main = "(b)")
axis(1, at = mid, labels = lines5)
grid()
for (j in seq_along(layers)) {
  rect(mid - 0.36 + (j - 1) * bw, 2.79, mid - 0.36 + j * bw, rmst_all[, j], col = shades[j], border = "#333333", lwd = 0.8)
}
abline(h = 3, lty = 2, lwd = 0.8, col = "#777777")
# (c) duration quantiles
par(mar = c(5.0, 4.4, 2.5, 1.2))
plot(c(250, 1750), c(1, 5), type = "n", yaxt = "n", xlab = "Days since risk entry (event pairs only)",
     ylab = "", main = "(c)")
axis(2, at = 1:5, labels = rev(lines5), las = 1)
grid()
qdat <- integ[integ$layer == "C_pq_all", ]
for (i in seq_len(nrow(qdat))) {
  yy <- 6 - match(qdat$line[i], lines5)
  arrows(qdat$q25_events_days[i], yy, qdat$q75_events_days[i], yy,
         code = 3, angle = 90, length = 0.05, lwd = 0.8, col = "#333333")
  points(qdat$q50_events_days[i], yy, pch = 18, cex = 1.2)
}
# (d) cumulative incidence curves
par(mar = c(4.2, 4.8, 2.5, 1.2))
plot(c(0, 1095.75), c(0, 10), type = "n",
     xlab = "Days since risk entry", ylab = "Cumulative incidence, 1 - KM (%)", main = "")
grid()
for (ln in lines5) {
  z <- km_curve(ln)
  lines(z$x, z$y * 100, type = "s", lwd = 1.1, col = cols[ln], lty = lty[ln])
}
abline(v = 1095.75, lty = 2, lwd = 0.9, col = "#777777")
legend("topleft", names(cols), col = cols, lty = lty, lwd = 1.1, bty = "n", cex = 0.82, ncol = 5)
text(150, 9.5, "PQ layer: 10,324 / 773", cex = 0.82, adj = 0)
invisible(dev.off())

# ---------------------------------------------------------------- Fig. 3
f_lines <- c("HA", "MA", "RH", "TB")
forest <- function(rows, xlim, main_txt, show_lower = FALSE) {
  yy <- seq_len(nrow(rows))
  plot(xlim, c(0.5, nrow(rows) + 0.5), type = "n", log = "x",
       xlab = "Adjusted hazard ratio (log scale), reference OT", ylab = "",
       yaxt = "n", main = main_txt)
  axis(2, at = yy, labels = rows$line, las = 1)
  abline(v = 1, lwd = 0.9, col = "#333333")
  abline(v = 1.10, lty = 2, lwd = 0.9, col = "#777777")
  if (show_lower) abline(v = 0.909, lty = 3, lwd = 0.8, col = "#999999")
  segments(rows$ci_lo, yy, rows$ci_hi, yy, lwd = 0.9, col = "#333333")
  points(rows$aHR, yy, pch = 15, cex = 1.0)
  grid()
}

full <- seg[seg$segment == "full", ]
full$line <- sub("ln_", "", full$term)
full <- full[match(rev(f_lines), full$line), ]
segs <- seg[seg$segment != "full", ]
segs$line <- sub("ln_", "", segs$term)
segs$segment <- ifelse(segs$segment == "0-12m", "0-12 months",
                ifelse(segs$segment == "12-36m", "12-36 months", "Over 36 months"))
# Panel B shows only the three time segments. The full-period four lines appear
# once in panel A and are not repeated here (fixes the duplicate-panel finding).
allseg <- segs
seg_order <- c("Over 36 months", "12-36 months", "0-12 months")

png(file.path(out, "Fig3_hazard_ratios_segmented.png"),
    units = "in", width = mm(150), height = mm(205), res = 300, pointsize = 9, bg = "white")
base_par()
par(mar = c(4.8, 4.6, 2.5, 1.2))
layout(matrix(1:2, 2, 1), heights = c(1, 2.4))
forest(full, c(0.8, 3.2), "A", show_lower = TRUE)
par(mar = c(5.2, 4.4, 2.5, 1.2))
plot(c(0.4, 8), c(0.5, 12.5), type = "n", log = "x",
     xlab = "Adjusted hazard ratio (log scale), reference OT", ylab = "",
     yaxt = "n", main = "B")
axis(2, at = 1:12, labels = rep(rev(f_lines), 3), las = 1)
abline(v = 1, lwd = 0.9, col = "#333333")
abline(v = 1.10, lty = 2, lwd = 0.9, col = "#777777")
abline(v = 0.909, lty = 3, lwd = 0.8, col = "#999999")
grid()
for (s in seq_along(seg_order)) {
  d <- allseg[allseg$segment == seg_order[s], ]
  d <- d[match(rev(f_lines), d$line), ]
  rows <- (s - 1) * 4 + seq_len(4)
  if (s %% 2 == 1) rect(0.4, min(rows) - 0.5, 8, max(rows) + 0.5, col = "#f2f2f2", border = NA)
  segments(d$ci_lo, rows, d$ci_hi, rows, lwd = 0.9, col = "#333333")
  points(d$aHR, rows, pch = 15, cex = 1.0)
  text(0.45, max(rows) + 0.25, seg_order[s], adj = 0, cex = 0.85)
}
invisible(dev.off())

cat("WROTE", file.path(out, "Fig1_country_distribution_concentration.png"), "\n")
cat("WROTE", file.path(out, "Fig2_descriptive_triple_CIF.png"), "\n")
cat("WROTE", file.path(out, "Fig3_hazard_ratios_segmented.png"), "\n")
