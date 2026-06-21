# import_products.py
import os
import django
import re

# Configurar Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'shop.settings')  # Cambia 'tu_proyecto' por el nombre real
django.setup()

from core.models import Shop

# Aquí van TODOS tus productos del HTML (copia y pega)
productos_data = [
    {
        'title': 'Car Seat Gap Filler Set of 2, Soft Foam Multifunctional Seat Side Gap Filler with Organizer & Hook Function, 3in1 Gap Stopper Universal Fit Car SUV Truck Fill The Gap Between Seat & Console',
        'price': '19.68',
        'image': 'https://m.media-amazon.com/images/I/81l3m2X4jlL._AC_SL1500_.jpg',
        'amazon_link': 'https://amzn.to/4ludOkN'
    },
    {
        'title': 'AstroAI Tire Inflator Portable Air Compressor Air Pump for Car Tires-Car Accessories, 9.8Ft Cord-12V DC-Powered Auto Pump with Digital Pressure Gauge, Emergency LED Light for Bicycle, Balloons, Yellow',
        'price': '28.79',
        'image': 'https://m.media-amazon.com/images/I/716tSu7xkqL._AC_SL1500_.jpg',
        'amazon_link': 'https://amzn.to/4ushSWz'
    },
    {
        'title': 'Deosk Car Trunk Organizer for SUV, Car Organizers and Storage with 6 Pocket, Car Accessories for Women/Men 50LWaterproof Polyester Trunk Organizer, Black',
        'price': '12.99',
        'image': 'https://m.media-amazon.com/images/I/71FeETwWagL._AC_SL1500_.jpg',
        'amazon_link': 'https://amzn.to/4saHtC3'
    },
    {
        'title': 'YONZEE 2-in-1 Car Steering Wheel Desk Tray & Car Seat Gap Filler Organizer – Foldable Carbon Fiber Look Table for Laptop, Eating Food, Writing – for Standard Round Steering Wheels',
        'price': '35.99',
        'image': 'https://m.media-amazon.com/images/I/81rn0LaW7QL._AC_SL1500_.jpg',
        'amazon_link': 'https://amzn.to/4bHX99X'
    },
    {
        'title': 'Car Seat Headrest Hooks - 2 Pack Universal Car Purse Hook, Leather Car Bag Purse Holder with Double Metal Hooks for Handbags, Grocery Bags, Bottles, Phones',
        'price': '12.99',
        'image': 'https://m.media-amazon.com/images/I/71GWHOM0cGL._AC_SL1500_.jpg',
        'amazon_link': 'https://amzn.to/4s73yRR'
    },
    {
        'title': 'Fredysu Car Visor Tissue Holder, Sun Visor Napkin Holder Backseat Tissue Case, Premium Car Tissue Box for car, Vehicle (Black)',
        'price': '9.99',
        'image': 'https://m.media-amazon.com/images/I/51LuzqV7QvL._AC_SL1001_.jpg',
        'amazon_link': 'https://amzn.to/4bGIPP4'
    },
    {
        'title': 'IIWEY N5 4 Channel Dash Cam 360° View, 1080P Front and Rear Inside, Left Right Dash Camera for Cars, 8 IR Lamps Night Vision, 5G WiFi & APP Control, G-Sensor, Parking Mode, with a Free 128GB SD Card',
        'price': '109.99',
        'image': 'https://m.media-amazon.com/images/I/71I1HFlHTjL._AC_SL1500_.jpg',
        'amazon_link': 'https://amzn.to/4bqLhry'
    },
    {
        'title': 'Portable Wireless with Apple CarPlay and Android Auto Screen for Car, 7" HD Touch Screen Car Stereo with Mirror Link, Bluetooth 5.2, Backup Camera, AUX,FM Transmitter for All Vehicle',
        'price': '45.04',
        'image': 'https://m.media-amazon.com/images/I/71DSwsbsw0L._AC_SL1500_.jpg',
        'amazon_link': 'https://amzn.to/47vzOWw'
    },
    {
        'title': 'GEVEELIFE Buffer Polisher, 6 Inch/7 Inch 1600W Rotary Car Buffer Polisher Waxer, 7 Variable Speed 1000-3500 RPM, Detachable Handle for Car, Boat Sanding, Polishing, Waxing',
        'price': '52.99',
        'image': 'https://m.media-amazon.com/images/I/81YsHl2bABL._AC_SL1500_.jpg',
        'amazon_link': 'https://amzn.to/3P7j6Xf'
    },
    {
        'title': 'Active Pets Orange Car Rear Seat Cover for Dogs, Durable Waterproof & Scratch Resistant Vehicle Backseat Protector, Nonslip Dog Accessory & Pet Protection for Back Seats, Machine Washable',
        'price': '39.98',
        'image': 'https://m.media-amazon.com/images/I/81x4GHMmYLL._AC_SL1500_.jpg',
        'amazon_link': 'https://amzn.to/4sc0ljV'
    },
    {
        'title': 'Winzwon Led Lights for Car Accessories Interior, Gifts for Him Her Men Women Teen Boys Girls, APP Control with USB Port Color Change Lights for Truck Decor',
        'price': '9.99',
        'image': 'https://m.media-amazon.com/images/I/71n8F93cKZL._AC_SL1500_.jpg',
        'amazon_link': 'https://amzn.to/3P6uToQ'
    },
    {
        'title': 'Leather Car Registration and Insurance Card Holder, Car Document Holder for Cards License with Magnetic Shut (Black, large)',
        'price': '7.99',
        'image': 'https://m.media-amazon.com/images/I/71WdWn9dCRL._AC_SL1500_.jpg',
        'amazon_link': 'https://amzn.to/4sFXq2N'
    },
    {
        'title': 'AICEL Sunglasses Holders for Car Sun Visor, Leather Eyeglasses Hanger Mounter, Magnetic Glasses Holder and Ticket Card Clip, Auto Interior Accessories Universal for SUV Pickup Truck',
        'price': '6.00',
        'image': 'https://m.media-amazon.com/images/I/71GwUlzRsxL._AC_SL1200_.jpg',
        'amazon_link': 'https://amzn.to/4dkG0nY'
    },
    {
        'title': 'Upgraded Car Center Console Cover,Microfiber Leather Car Armrest Cover Cushion with 2 Storage Bags,Car Armrest Storage Box Interior Accessories for Most Vehicles (Black)',
        'price': '9.99',
        'image': 'https://m.media-amazon.com/images/I/71Ebc3VTE1L._AC_SL1500_.jpg',
        'amazon_link': 'https://amzn.to/47230nV'
    },
    {
        'title': 'Foldable Trash Can, Hanging Waterproof Leakproof Storage Bag with Large Capacity, Car Interior Accessories (Large)',
        'price': '13.99',
        'image': 'https://m.media-amazon.com/images/I/71bMPYtqX1L._AC_SL1200_.jpg',
        'amazon_link': 'https://amzn.to/4uqtDNz'
    },
    {
        'title': 'Chemical Guys Car Detailing Kit, Car Cleaning Kit with Total Interior Cleaner & Protectant, Sprayable Wheel Cleaner, Car Wash Soap, Bucket, Brushes, and Detailing Accessories - 17 Piece Wash Kit',
        'price': '99.99',
        'image': 'https://m.media-amazon.com/images/I/81hqBEBd0EL._AC_SL1500_.jpg',
        'amazon_link': 'https://amzn.to/4bnYcKT'
    },
    {
        'title': '36Pcs Car Detailing Kit, Car Detailing Brush Set, Car Cleaning Kit, Auto Detailing Tools for Interior Exterior Wheels, Professional Car Wash Accessories with Windshield Cleaning Tool and Storage Box',
        'price': '22.99',
        'image': 'https://m.media-amazon.com/images/I/819ffeSGh0L._AC_SL1500_.jpg',
        'amazon_link': 'https://amzn.to/4uw7wFa'
    },
    {
        'title': 'DSV Standard Window Squeegee for Car Windows, 2-in-1 Window Cleaner for Car Windshield, Gas Station, Shower, and Glass | Auto Squeegee with 17.5" Handle, 8" Soft Rubber Blade & Highly Absorbent Sponge',
        'price': '9.99',
        'image': 'https://m.media-amazon.com/images/I/71Xcc9Cp3rL._AC_SL1500_.jpg',
        'amazon_link': 'https://amzn.to/47tFoZy'
    },
]

def import_products():
    print(f"Encontrados {len(productos_data)} productos para importar")
    
    created = 0
    skipped = 0
    
    for data in productos_data:
        # Verificar si ya existe (por el título o por el link)
        if not Shop.objects.filter(amazon_link=data['amazon_link']).exists():
            Shop.objects.create(
                title=data['title'],
                price=data['price'],
                image=data['image'],
                amazon_link=data['amazon_link']
            )
            created += 1
            print(f"✅ Creado: {data['title'][:50]}...")
        else:
            skipped += 1
            print(f"⏭️  Ya existe: {data['title'][:50]}...")
    
    print(f"\n📊 Resumen:")
    print(f"   - Creados: {created}")
    print(f"   - Omitidos: {skipped}")
    print(f"   - Total en BD: {Shop.objects.count()}")

if __name__ == '__main__':
    import_products()