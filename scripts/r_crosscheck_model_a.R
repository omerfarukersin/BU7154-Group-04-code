#!/usr/bin/env Rscript
# Independent re-estimate of Model A in R, as a cross-check of the Python results.
#
# For each city it fits the same Negative Binomial model (NB2, MASS::glm.nb) on
# all listings and on short-term listings, and compares every coefficient with
# the Python estimates saved in results/<city>/.
#
# Usage: Rscript r_crosscheck_model_a.R
#   The data and results folders are found from the script's own location.
#   Run the city notebooks first: they write the model data files read here.

suppressMessages(library(MASS))

# Project root = the folder above this script
args <- commandArgs(trailingOnly = FALSE)
script <- sub("--file=", "", args[grep("--file=", args)])
root <- normalizePath(file.path(dirname(script), ".."))

# The core predictors of Model A (long_stay enters the all-listings model only)
core <- c("superhost", "host_years_z", "log_host_listings_z", "accommodates_z",
          "n_amenities_z", "entire_home", "log_price_z", "price_missing",
          "long_stay")

out <- data.frame()
for (spec in c("all", "short-term")) {
  for (city in c("Edinburgh", "Istanbul")) {
    # Model data written by the city notebook
    f <- file.path(root, "data", tolower(city),
                   paste0(city, "_model_data.csv.gz"))
    d <- read.csv(gzfile(f))
    # Short-term = minimum stay under 30 nights
    if (spec == "short-term") d <- d[d$long_stay == 0, ]

    # Python's incidence rate ratios for the same model
    py_file <- ifelse(spec == "all", "model_a_irr.csv", "model_a_st_irr.csv")
    py <- read.csv(file.path(root, "results", tolower(city), py_file),
                   row.names = 1)

    # Use exactly the predictors that Python kept for this city
    vars <- intersect(core, rownames(py))
    d <- d[complete.cases(d[, c("number_of_reviews", vars)]), ]
    fml <- as.formula(paste("number_of_reviews ~",
                            paste(vars, collapse = " + ")))
    m <- glm.nb(fml, data = d, maxit = 200)

    # Compare on the coefficient scale: log(IRR) from Python against R
    r_coef <- coef(m)
    py_coef <- log(py[c("Intercept", vars), "IRR"])
    names(py_coef) <- c("(Intercept)", vars)
    cmp <- data.frame(spec = spec, city = city, term = names(r_coef),
                      coef_R = r_coef,
                      coef_Python = py_coef[names(r_coef)],
                      row.names = NULL)
    cmp$abs_diff <- abs(cmp$coef_R - cmp$coef_Python)

    cat(sprintf(paste0("\n%s (%s): n = %d, theta (1/alpha) = %.4f, ",
                       "alpha = %.4f, max |coef difference| = %.5f\n"),
                city, spec, nrow(d), m$theta, 1 / m$theta,
                max(cmp$abs_diff)))
    print(cmp, digits = 4)
    out <- rbind(out, cmp)
  }
}

# Save the comparison table and give a verdict
qa_dir <- file.path(root, "results", "qa")
dir.create(qa_dir, showWarnings = FALSE, recursive = TRUE)
write.csv(out, file.path(qa_dir, "r_crosscheck_model_a.csv"), row.names = FALSE)

worst <- max(out$abs_diff)
cat("\nPASS if every |difference| < 0.01 (our tolerance for a cross-check)\n")
cat(sprintf("Overall max |difference|: %.5f -> %s\n",
            worst, ifelse(worst < 0.01, "PASS", "CHECK")))
