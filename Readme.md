How Merging Data Can Cause Mistakes: Lessons from a Sales Data Project with Pandas

This project shows how using `pandas.merge()` carelessly can lead to incorrect or misleading results — especially when mixing grouped (pre-aggregated) data with raw rows.

It’s based on a real mistake I made while working on a sales dataset — and what I learned by fixing it.

---

-## What’s in This Project?

merge-lesson/
├── sales.csv # sample data: individual sales records
├── products.csv # sample data: product summary with total quantity & revenue
├── merge_issue.py # Py code showing the mistake and the fix
├── merge_mistake_blog.md # Blog post
└── README.md # This file

-## What You Will Learn

- How merging can repeat values in many-to-one joins
- Why combining summary data with detailed data inflates totals
- How to check your merge by comparing row counts before and after
- Tips to avoid accidental double-counting.


-## How to Get Started

1. Clone or download this repo.
2. Open and run `merge_issue.py` to walk through the example.

Key Lessons
## Don’t mix pre-aggregated data with raw rows unless you really know what you're doing.
## Always check row counts before and after merging to spot unexpected duplications.
## Pandas is powerful — but silent. It won’t warn you about merge mistakes. You have to catch them.

Questions or Suggestions?
Open an issue or DM me — let’s learn from these hidden data bugs together!