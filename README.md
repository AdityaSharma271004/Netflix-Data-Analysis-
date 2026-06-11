# 🎬 Netflix Data Analysis Project

An exploratory data analysis (EDA) of Netflix's content library using Python, uncovering trends in content type, ratings, duration, country distribution, and release history.

---

## 📊 Project Overview

This project analyzes the [Netflix Titles Dataset](https://www.kaggle.com/datasets/adityasharma271004/netflix-data-csv) from Kaggle to answer questions like:
- How does Netflix's movie count compare to TV shows?
- Which countries produce the most Netflix content?
- How has content volume grown over the years?
- What are the most common content ratings?
- How long are Netflix movies on average?

---

## 📁 Dataset

| Field | Details |
|-------|---------|
| Source | Kaggle — `netflix_titles.csv` |
| Records | ~8,000+ titles |
| Key Columns | `type`, `title`, `country`, `release_year`, `rating`, `duration` |

---

## 🔍 Key Findings

- **Movies dominate**: ~5,600 movies vs ~2,200 TV shows (2.5:1 ratio)
- **Top rating**: TV-MA accounts for 36.8% of all content, followed by TV-14 at 24.2%
- **Movie sweet spot**: Most movies are 80–110 minutes long
- **Content explosion**: Netflix's library was minimal before 2010, then grew rapidly, peaking around 2019–2020
- **US leads by far**: The United States has 2,700+ titles; India is a distant second with ~1,000
- **Global reach**: South Korea, Japan, UK, Canada, Spain, France, Mexico & Egypt also feature in the top 10

---

## 📈 Visualizations

| Chart | Description |
|-------|-------------|
| Bar Chart | Movies vs TV Shows count |
| Pie Chart | Content rating distribution |
| Histogram | Distribution of movie durations |
| Scatter Plot | Release year vs number of shows |
| Horizontal Bar | Top 10 content-producing countries |
| Line Chart | Movies and TV shows released per year (comparison) |

---

## 🛠️ Tech Stack

- **Python 3**
- **Pandas** — data loading and cleaning
- **Matplotlib** — all visualizations

---

## 🚀 Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/your-username/netflix-data-project.git
cd netflix-data-project
```

### 2. Install dependencies
```bash
pip install pandas matplotlib
```

### 3. Add the dataset
Download `netflix_titles.csv` from [Kaggle](https://www.kaggle.com/datasets/adityasharma271004/netflix-data-csv) and place it in the project root, or update the path in the notebook.

### 4. Run the notebook
Open and run `Netflix_data_Project.ipynb` in Jupyter or on [Kaggle](https://www.kaggle.com/code/adityasharma271004/netflix-data-project).

---

## 📂 Project Structure

```
netflix-data-project/
│
├── Netflix_data_Project.ipynb   # Main analysis notebook
├── netflix_titles.csv           # Dataset (download from Kaggle)
└── README.md                    # Project documentation
```

---

## 🙋 Author

**Aditya Sharma**
- Kaggle: [@adityasharma271004](https://www.kaggle.com/adityasharma271004)

---

## 📜 License

This project is open source and available under the [MIT License](LICENSE).
