from app import app, db, Product

with app.app_context():
   
    Product.query.delete()
    print("Old test products cleared...")

    products_data = [
        {"id": 1, "brand": "Story", "name": "Story Sky Blue Printed Shirt", "price": 449, "category": "tops", "gender": "men", "image": "images/tops/tops9.jpg"},
        {"id": 2, "brand": "UrbanKicks", "name": "Lavender Oversized Tshirt", "price": 399, "category": "tops", "gender": "men", "image": "images/tops/tops2.jpg"},
        {"id": 3, "brand": "Story", "name": "Story Sage Green Satin Shirt", "price": 449, "category": "tops", "gender": "men", "image": "images/tops/tops6.jpg"},
        {"id": 4, "brand": "Story", "name": "Story Casual Shirt", "price": 550, "category": "tops", "gender": "men", "image": "images/tops/tops4.jpg"},
        {"id": 5, "brand": "Story", "name": "Story Green Casual Shirt", "price": 449, "category": "tops", "gender": "men", "image": "images/tops/tops1.jpg"},
        {"id": 6, "brand": "Velneck", "name": "Velneck Striped Polo", "price": 199, "category": "tops", "gender": "men", "image": "images/tops/tops8.jpg"},
        {"id": 7, "brand": "Urban Kicks", "name": "UK Brown Printed Shirt", "price": 249, "category": "tops", "gender": "men", "image": "images/tops/tops5.jpg"},
        {"id": 8, "brand": "Story", "name": "Story White Half Sleeve Shirt", "price": 449, "category": "tops", "gender": "men", "image": "images/tops/tops3.jpg"},
        {"id": 9, "brand": "Velneck", "name": "Velneck Striped Polo Gray", "price": 199, "category": "tops", "gender": "men", "image": "images/tops/tops10.jpg"},
        {"id": 10, "brand": "Nuon", "name": "Light Blue Cargo-Style Jeans", "price": 1299, "category": "bottoms", "gender": "men", "image": "images/bottoms/jeans1.jpg"},
        {"id": 11, "brand": "ETA", "name": "ETA cream Mid-Rise Cotton Relaxed Fit Chinos", "price": 1499, "category": "bottoms", "gender": "men", "image": "images/bottoms/jeans2.jpg"},
        {"id": 12, "brand": "Nuon", "name": "Nuon Off-White Mid - Rise Relaxed - Fit Jeans", "price": 1699, "category": "bottoms", "gender": "men", "image": "images/bottoms/jeans5.jpg"},
        {"id": 13, "brand": "Nuon", "name": "Nuon Blue Relaxed - Fit Mid - Rise Jeans", "price": 1299, "category": "bottoms", "gender": "men", "image": "images/bottoms/jeans6.jpg"},
        {"id": 14, "brand": "Nuon", "name": "Light Blue Cargo-Style Jeans", "price": 1299, "category": "bottoms", "gender": "men", "image": "images/bottoms/jeans1.jpg"},
        {"id": 15, "brand": "ETA", "name": "ETA Grey Mid-Rise Slim-Fit Cotton Chinos", "price": 999, "category": "bottoms", "gender": "men", "image": "images/bottoms/jeans4.jpg"},
        {"id": 16, "brand": "Ascot", "name": "Ascot Beige Relaxed-Fit Mid-Rise Cotton Chinos", "price": 1899, "category": "bottoms", "gender": "men", "image": "images/bottoms/jeans3.jpg"},
        {"id": 17, "brand": "Adidas", "name": "Adidas Duramo SL black/metallic", "price": 5842.86, "category": "shoes", "gender": "men", "image": "images/shoes/male/shoes1.jpg"},
        {"id": 18, "brand": "Adidas", "name": "Adidas Galaxy 7 Black", "price": 7191.22, "category": "shoes", "gender": "men", "image": "images/shoes/male/shoes2.jpg"},
        {"id": 19, "brand": "Adidas", "name": "Adidas Stan Smith CS unisex", "price": 7640.67, "category": "shoes", "gender": "men", "image": "images/shoes/male/shoes3.jpg"},
        {"id": 20, "brand": "Adidas", "name": "Adidas Campus 00s in Grey", "price": 11236.28, "category": "shoes", "gender": "men", "image": "images/shoes/male/shoes4.jpg"},
        {"id": 21, "brand": "Adidas", "name": "Adidas Runfalcon 5 Olive/Strata", "price": 7191.22, "category": "shoes", "gender": "men", "image": "images/shoes/male/shoes5.jpg"},
        {"id": 22, "brand": "Adidas", "name": "Adidas Alphabounce", "price": 5842.86, "category": "shoes", "gender": "men", "image": "images/shoes/male/shoes6.jpg"},
        {"id": 23, "brand": "Adidas", "name": "Adidas Niteball 3", "price": 7191.22, "category": "shoes", "gender": "men", "image": "images/shoes/male/shoes7.jpg"},
        {"id": 24, "brand": "ASICS", "name": "ASICS Novablast 3 TR", "price": 12135.18, "category": "shoes", "gender": "men", "image": "images/shoes/male/shoes8.jpg"},
        {"id": 25, "brand": "LACOSTE", "name": "ALCOSTE L001 Set 125 in Grey", "price": 11236.28, "category": "shoes", "gender": "men", "image": "images/shoes/male/shoes9.jpg"},
        {"id": 26, "brand": "LACOSTE", "name": "LACOSTE Lerond Set 125 1 CFA", "price": 8539.57, "category": "shoes", "gender": "men", "image": "images/shoes/male/shoes10.jpg"},
        {"id": 27, "brand": "Nike", "name": "Nike Air Force 1 Black", "price": 9348.58, "category": "shoes", "gender": "men", "image": "images/shoes/male/shoes11.jpg"},
        {"id": 28, "brand": "PUMA", "name": "PUMA Exotec Nitro Black & Red Sneakers", "price": 8539.57, "category": "shoes", "gender": "men", "image": "images/shoes/male/shoes12.jpg"},
        {"id": 29, "brand": "DOMIN8", "name": "Women’s Smooth & Stretchable Raglan Sleeve Graphic Print Tunic with Curve Hem Tshirt", "price": 1250, "category": "tops", "gender": "women", "image": "images/tops/female/tops1.jpg"},
        {"id": 30, "brand": "TAGAS", "name": "Geometric Regular Fit Floral Print Round Nack Full l Long Sleeve Trendy TOP for Womens", "price": 1643, "category": "tops", "gender": "women", "image": "images/tops/female/tops2.jpg"},
        {"id": 31, "brand": "FebQ ", "name": "FebQ Printed Shirt Style Top for Women", "price": 2043, "category": "tops", "gender": "women", "image": "images/tops/female/tops3.jpg"},
        {"id": 32, "brand": "Gufrina", "name": "Gufrina Women's Cream Floral Printed Western Shirt with Button Down Front, Short Puff Sleeves and Relaxed Fit Silhouette", "price": 1784, "category": "tops", "gender": "women", "image": "images/tops/female/tops4.jpg"},
        {"id": 33, "brand": "Max", "name": "Max Women's Cotton Regular Fit Textured Round Neck T-Shirt", "price": 1449, "category": "tops", "gender": "women", "image": "images/tops/female/tops5.jpg"},
        {"id": 34, "brand": "Max", "name": "Max Women's Cotton Regular Fit Top", "price": 2999, "category": "tops", "gender": "women", "image": "images/tops/female/tops6.jpg"},
        {"id": 35, "brand": "Jawdrobe", "name": "Cotton Blend Oversized Fit Half Sleeve Printed Round Neck T-Shirt for Women", "price": 1050, "category": "tops", "gender": "women", "image": "images/tops/female/tops7.jpg"},
        {"id": 36, "brand": "Leriya Fashion", "name": "Leriya Fashion Women's Polycotton Regular Fit Trendy Korean Oversized Drop Shoulder Street Style Top | Baggy Fit Summer Tee ", "price": 1300, "category": "tops", "gender": "women", "image": "images/tops/female/tops8.jpg"},
        {"id": 37, "brand": "GLASGO", "name": "GLASGO Women’s Cotton Pajama Set with Top & Pants|| Korean Night Suit|| Lightweight Printed Set || Soft & Comfy Sleepwear", "price": 800, "category": "tops", "gender": "women", "image": "images/tops/female/tops9.jpg"},
        {"id": 38, "brand": "TOPLOT", "name": "TOPLOT Women's Floral Regular Fit Shirt", "price": 1900, "category": "tops", "gender": "women", "image": "images/tops/female/tops10.jpg"},
        {"id": 39, "brand": "GRECIILOOKS", "name": "GRECIILOOKS Women Poly Lycra Standard Length Oversized Jacket Korean Style Casual Outerwear | Streetwear Party Jacket with Trendy Loose Fit", "price": 950, "category": "tops", "gender": "women", "image": "images/tops/female/tops11.jpg"},
        {"id": 40, "brand": "LITZO", "name": "LITZO Top for Women Regular Fit Latest Stylish Office Wear Western Top (L-23-24)", "price": 499, "category": "tops", "gender": "women", "image": "images/tops/female/tops12.jpg"},
        {"id": 41, "brand": "PowerSutra", "name": "Women Mid Waist Bell Bottom Stretch Trouser", "price": 1343, "category": "bottoms", "gender": "women", "image": "images/bottoms/female/bottoms1.jpg"},
        {"id": 42, "brand": "zuri", "name": "Women Relaxed Regular Fit Mid-Rise Cotton Trousers", "price": 899, "category": "bottoms", "gender": "women", "image": "images/bottoms/female/bottoms2.jpg"},
        {"id": 43, "brand": "GULABOSITABO", "name": "Women Straight Fit Trousers with Pleated Bottoms", "price": 1199, "category": "bottoms", "gender": "women", "image": "images/bottoms/female/bottoms3.jpg"},
        {"id": 44, "brand": "ZARA", "name": "Women Straight Fit Trousers with Pleated Bottoms", "price": 1599, "category": "bottoms", "gender": "women", "image": "images/bottoms/female/bottoms4.jpg"},
        {"id": 45, "brand": "Levi's", "name": "Women Straight Fit Trousers with Pleated Bottoms", "price": 1099, "category": "bottoms", "gender": "women", "image": "images/bottoms/female/bottoms5.jpg"},
        {"id": 46, "brand": "Tommy Hilfiger", "name": "Women Flared Mid-Rise Highly Distressed Light Fade Jeans", "price": 1499, "category": "bottoms", "gender": "women", "image": "images/bottoms/female/bottoms6.jpg"},
        {"id": 47, "brand": "MS BOTTOM", "name": "Women Pleated Trousers", "price": 1399, "category": "bottoms", "gender": "women", "image": "images/bottoms/female/bottoms7.jpg"},
        {"id": 48, "brand": "Gap", "name": "Women Printed Pure Cotton Bagru Dhoti Pants", "price": 999, "category": "bottoms", "gender": "women", "image": "images/bottoms/female/bottoms8.jpg"},
        {"id": 49, "brand": "AADVI FASHION", "name": "Women Boot-Leg High Rise Blue Jeans", "price": 699, "category": "bottoms", "gender": "women", "image": "images/bottoms/female/bottoms9.jpg"},
        {"id": 50, "brand": "MS BOTTOM ", "name": "Women Regular Fit Black Viscose Rayon Trousers", "price": 1799, "category": "bottoms", "gender": "women", "image": "images/bottoms/female/bottoms10.jpg"},
        {"id": 51, "brand": "Levis ", "name": " Myx Women Relaxed Cotton Flared Palazzo ", "price": 3999, "category": "bottoms", "gender": "women", "image": "images/bottoms/female/bottoms11.jpg"},
        {"id": 52, "brand": "H&M", "name": " Preneum Women's Striped Wide-Leg High-Waisted Korean-Inspired Comfortable & Stylish and Formal Bell Bottom Trouser Pant ", "price": 3999, "category": "bottoms", "gender": "women", "image": "images/bottoms/female/bottoms12.jpg"},
        {"id": 53, "brand": "Adidas", "name": "Adidas Rapidasport K", "price": 6292.31, "category": "shoes", "gender": "women", "image": "images/shoes/female/shoes4.jpg"},
        {"id": 54, "brand": "Adidas", "name": "Adidas Gazelle Black", "price": 8899.13, "category": "shoes", "gender": "women", "image": "images/shoes/female/shoes1.jpg"},
        {"id": 55, "brand": "Adidas", "name": "Adidas Gazelle Pink", "price": 8090.12, "category": "shoes", "gender": "women", "image": "images/shoes/female/shoes2.jpg"},
        {"id": 56, "brand": "Adidas", "name": "Adidas Stan Smith CS W", "price": 7640.67, "category": "shoes", "gender": "women", "image": "images/shoes/female/shoes5.jpg"},
        {"id": 57, "brand": "Adidas", "name": "Adidas Ultraboost 22", "price": 7191.22, "category": "shoes", "gender": "women", "image": "images/shoes/female/shoes6.jpg"},
        {"id": 58, "brand": "Adidas", "name": "ASICS GT-1000 Black/Orchid", "price": 9438.47, "category": "shoes", "gender": "women", "image": "images/shoes/female/shoes7.jpg"},
        {"id": 59, "brand": "Adidas", "name": "ASICS GT-2000 12 in Sage/White", "price": 9438.47, "category": "shoes", "gender": "women", "image": "images/shoes/female/shoes8.jpg"},
        {"id": 60, "brand": "Nike", "name": "Nike Air Force 1 LV8 Team Red GS", "price": 8090.12, "category": "shoes", "gender": "women", "image": "images/shoes/female/shoes9.jpg"},
        {"id": 61, "brand": "Nike", "name": "Nike Phantom GX Academy IC - Black", "price": 6112.53, "category": "shoes", "gender": "women", "image": "images/shoes/female/shoes10.jpg"},
        {"id": 62, "brand": "Puma", "name": "Puma RS-X Reinvention Trainers", "price": 8899.13, "category": "shoes", "gender": "women", "image": "images/shoes/female/shoes11.jpg"},
        {"id": 63, "brand": "Skechers", "name": "Skechers Go Run Now Black", "price": 7191.22, "category": "shoes", "gender": "women", "image": "images/shoes/female/shoes12.jpg"},
        {"id": 64, "brand": "Nike", "name": "Nike Air Force 1 LV8 Team Red GS", "price": 8090.12, "category": "shoes", "gender": "women", "image": "images/shoes/female/shoes9.jpg"},
        {"id": 65, "brand": "UGG Fuzz", "name": "UGG Fuzz Sugar Cross Slide – Natural", "price": 5393.41, "category": "shoes", "gender": "women", "image": "images/shoes/female/shoes13.jpg"},
        {"id": 66, "brand": "Fashion Frill", "name": "Fashion Frill Stylish Bracelet for Men Stainless Steel Hand Chain Band Jewellery Accessories For Boys Gift for Husband & Boyfriend", "price": 5393.41, "category": "accessories", "gender": "men", "image": "images/accesories/male/accesories1.jpg"},
        {"id": 67, "brand": "SQUISHCO", "name": "Anime Necklace for Men and Women, Black Anime Accessories, Perfect for Comic Con Dress Up Parties Halloween,Collectible for Anime Fans", "price": 1299, "category": "accessories", "gender": "men", "image": "images/accesories/male/accesories2.jpg"},
        {"id": 68, "brand": "Shining Diva Fashion", "name": "Shining Diva Fashion Genuine Leather Bracelet Wraps Casual Skin Friendly Bracelets for Men", "price": 1699, "category": "accessories", "gender": "men", "image": "images/accesories/male/accesories3.jpg"},
        {"id": 69, "brand": "MEENAZ Bracelet", "name": "MEENAZ Bracelet for Men brother boyfriend gents Fashion Rose gold Bracelet for Boys Stainless Steel stylish hand cuff Gold Kada for men Cuff accessories golden mens Bracelets open kada adjustable 592", "price": 1090, "category": "accessories", "gender": "men", "image": "images/accesories/male/accesories4.jpg"},
        {"id": 70, "brand": "BOHENOOR", "name": "Wooden Bracelet for Men | 4-Line Boho Style Wood Beads Bracelet with Stretchable Elastic Band | Comfortable Men’s Accessory", "price": 1900.41, "category": "accessories", "gender": "men", "image": "images/accesories/male/accesories5.jpg"},
        {"id": 71, "brand": "XTRIM", "name": "XTRIM Protekt - Universal Bike Riding Gloves for Men (Medium) Sloping Finger Knuckles, Bike Accessories, Touchscreen Compatible Fingertips, Suede Padding, Gloves for Protection, Washable", "price": 1350.41, "category": "accessories", "gender": "men", "image": "images/accesories/male/accesories6.jpg"},
        {"id": 72, "brand": "Shining Diva Fashion", "name": "Shining Diva Fashion Latest Stylish Multilayer Gold Plated Bangle Bracelet for Women Set of 6", "price": 2999, "category": "accessories", "gender": "women", "image": "images/accesories/female/accesories1.jpg"},
        {"id": 73, "brand": "Cerrito", "name": "Cerrito Hair Claw Clips for Women Girls – 3 Large and 3 Small Pcs Strong Hold Clamps for Thick Thin Hair, Matte Nonslip Jaw Clips, Neutral Butterfly Claw, Styling, Ponytail Holder, Multicolor", "price": 899, "category": "accessories", "gender": "women", "image": "images/accesories/female/accesories2.jpg"},
        {"id": 74, "brand": "Shining Diva Fashion", "name": "Shining Diva Fashion 22pcs Latest Stylish Stackable Kunckle Rings Set for Women and Girls Butterfly Heart Boho Gold and Silver Plated Rings", "price": 2090, "category": "accessories", "gender": "women", "image": "images/accesories/female/accesories3.jpg"},
        {"id": 75, "brand": "MEENAZ", "name": "MEENAZ pendant necklace chain for women girls Love anti tarnish stainless steel gold stylish Neck Chain | Heart Locket | Modern Design | Birthday Gift Valentine| Aesthetic Jewellery | Accessories", "price": 3090, "category": "accessories", "gender": "women", "image": "images/accesories/female/accesories4.jpg"},
        {"id": 76, "brand": "Young & Forever", "name": "Young & Forever Gift D'vine Natural Gemstones Reiki Crystal Semi Precious Crystal Beads Combo Layered Bracelets For Women", "price": 2599, "category": "accessories", "gender": "women", "image": "images/accesories/female/accesories5.jpg"},
        {"id": 77, "brand": "Atrube's", "name": "Atrube's Satin Silk Scrunchies for Women or Girls, Hair Ties, Ponytail Holder, Women Hair Accessories,Ponytail holders for girls Fluffy Scrunchy Best Gift for Girls, women,sisters", "price": 1500, "category": "accessories", "gender": "women", "image": "images/accesories/female/accesories6.jpg"}
    ]

    # Add them all to the database
    for data in products_data:
        new_product = Product(
            id=data["id"],
            brand=data["brand"],
            name=data["name"],
            price=data["price"],
            category=data["category"],
            gender=data["gender"],
            image=data["image"]
        )
        db.session.add(new_product)
    
    db.session.commit()
    print(f"Successfully added {len(products_data)} products to the database!")