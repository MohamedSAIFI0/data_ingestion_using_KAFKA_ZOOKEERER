# 🚀 Kafka → MySQL Pipeline

Un pipeline de données simple qui lit des produits depuis un fichier texte, les publie sur un topic **Apache Kafka**, puis les consomme et les insère dans une base de données **MySQL** — le tout orchestré avec **Docker Compose**.

---

## 📐 Architecture

```
data.txt  →  producer.py  →  [Kafka: products-topic]  →  consumer.py  →  MySQL (kafka_db)
```

| Composant       | Rôle                                              |
|----------------|---------------------------------------------------|
| `producer.py`  | Lit `data.txt` et publie chaque ligne sur Kafka   |
| `consumer.py`  | Consomme les messages et les insère dans MySQL    |
| Kafka + Zookeeper | Broker de messages                             |
| MySQL          | Base de données de destination                    |

---

## 📁 Structure du projet

```
.
├── docker-compose.yml   # Zookeeper + Kafka + MySQL
├── producer.py          # Producteur Kafka
├── consumer.py          # Consommateur Kafka → MySQL
├── data.txt             # Données source (name,price par ligne)
└── README.md
```

---

## ⚙️ Prérequis

- [Docker & Docker Compose](https://docs.docker.com/get-docker/)
- Python 3.8+
- Packages Python :

```bash
pip install kafka-python mysql-connector-python
```

---

## 🚀 Démarrage rapide

### 1. Lancer les services Docker

```bash
docker-compose up -d
```

Vérifie que les conteneurs sont bien démarrés :

```bash
docker ps
```

> ⏳ Attendre ~15 secondes que Kafka et MySQL soient pleinement initialisés.

---

### 2. Créer la table MySQL

Se connecter à MySQL et créer la table `products` :

```bash
docker exec -it mysql mysql -u saifi -ppassword kafka_db
```

```sql
CREATE TABLE IF NOT EXISTS products (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    price DECIMAL(10, 2) NOT NULL
);
```

---

### 3. Préparer le fichier de données

Le fichier `data.txt` doit contenir une ligne par produit au format `nom,prix` :

```
Apple,1.50
Banana,0.75
Orange,2.00
Laptop,999.99
```

---

### 4. Lancer le consommateur

Dans un premier terminal :

```bash
python consumer.py
```

> Le consommateur reste en écoute en attente de messages.

---

### 5. Lancer le producteur

Dans un second terminal :

```bash
python producer.py
```

Le producteur lit `data.txt` et envoie chaque produit sur le topic `products-topic`.

---

## 🔍 Vérifier les données insérées

```bash
docker exec -it mysql mysql -u saifi -ppassword kafka_db -e "SELECT * FROM products;"
```

---

## 🐳 Services Docker

| Service     | Port  | Credentials                       |
|-------------|-------|-----------------------------------|
| Zookeeper   | 2181  | —                                 |
| Kafka       | 9092  | —                                 |
| MySQL       | 3306  | user: `saifi` / password: `password` |

---

## 🛑 Arrêter les services

```bash
docker-compose down
```

Pour supprimer également les volumes (données MySQL) :

```bash
docker-compose down -v
```

---

## 📌 Notes

- Le topic `products-topic` est créé automatiquement par Kafka lors du premier envoi.
- Le `group_id` du consommateur est `my-group` — changer cette valeur pour rejouer les messages depuis le début.
- Le `auto_offset_reset='earliest'` garantit que les messages non encore lus sont toujours consommés.