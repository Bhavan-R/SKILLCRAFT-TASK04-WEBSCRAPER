# 🛒 E-Commerce Web Scraper (Python)

---

## 📌 1. Project Overview
This project is a Python-based web scraping application that extracts product details such as product name, price, and rating from an e-commerce website. The extracted data is stored in a structured CSV file for further analysis and usage.

---

## 🎯 2. Objective
- Automate product data extraction  
- Collect structured data (name, price, rating)  
- Store data in CSV format  
- Demonstrate real-world scraping concepts  

---

## ⚙️ 3. Working Principle
The program works in the following steps:

1. Sends HTTP request to the website  
2. Fetches HTML content  
3. Parses HTML using BeautifulSoup  
4. Extracts product details  
5. Processes data  
6. Stores data in CSV file  

---

## 🚀 4. Features
- Extracts product name, price, and rating  
- Converts rating to numeric format  
- Stores data in CSV  
- Fast and efficient execution  
- Beginner-friendly design  

---

## 🛠️ 5. Technologies Used
- Python  
- Requests  
- BeautifulSoup  
- CSV  

---

## 📁 6. Project Structure
```

Ecommerce-Web-Scraper/
│── scraper.py
│── products.csv
│── README.md
│── screenshots/
│     └── output.png

````id="struct1"

---

## ▶️ 7. How to Run

### Step 1: Install Dependencies
```bash
pip install requests beautifulsoup4
````

### Step 2: Run the Program

```bash id="run1"
python scraper.py
```

### Step 3: Output

* `products.csv` file will be created automatically

---

## 📊 8. Sample Output

```id="sample1"
Product Name,Price,Rating
A Light in the Attic,£51.77,3
Tipping the Velvet,£53.74,1
```

---

## 🖼️ 9. Output Screenshot

<img width="1919" height="1019" alt="image" src="https://github.com/user-attachments/assets/880df7cb-e6c1-446a-8476-9c6b28712b0f" />

<img width="1919" height="1012" alt="image" src="https://github.com/user-attachments/assets/5e92695e-cdf4-4396-97b3-ddf565ba6d77" />

<img width="1919" height="1020" alt="image" src="https://github.com/user-attachments/assets/02b72795-9415-44eb-b48b-a719cd537f05" />

<img width="1919" height="1024" alt="image" src="https://github.com/user-attachments/assets/cc158b65-2189-4f2b-b27f-0f3e54997325" />


---

## ⚠️ 10. Notes

* Uses demo website for safe scraping
* Avoid scraping restricted websites
* Internet connection required

---

## 🚀 11. Future Enhancements

* Multi-page scraping
* Excel export
* GUI version
* Data filtering

---

## 🏁 12. Conclusion

This project demonstrates web scraping using Python with practical implementation of data extraction, parsing, and storage techniques. It is suitable for internship-level submissions.

---

## 💯 13. Author

**Bhavan R**
