"""
Food Classifier Test Image Downloader
Downloads sample food images for testing the classifier
"""

import urllib.request
import os
import sys

# Create test images folder
os.makedirs('test_images', exist_ok=True)

# Test images with URLs (free from Unsplash)
test_images = {
    'apple.jpg': 'https://images.unsplash.com/photo-1560806887-1e4cd0b6cbd6?w=800',
    'banana.jpg': 'https://images.unsplash.com/photo-1571771894821-ce9b6c11b08e?w=800',
    'orange.jpg': 'https://images.unsplash.com/photo-1580052614034-c55d20bfee3b?w=800',
    'strawberry.jpg': 'https://images.unsplash.com/photo-1464965911861-746a04b4bca6?w=800',
    'broccoli.jpg': 'https://images.unsplash.com/photo-1459411621453-7b03977f4bfc?w=800',
    'carrot.jpg': 'https://images.unsplash.com/photo-1598170845058-32b9d6a5da37?w=800',
    'pizza.jpg': 'https://images.unsplash.com/photo-1565299624946-b28f40a0ae38?w=800',
    'burger.jpg': 'https://images.unsplash.com/photo-1568901346375-23c9450c58cd?w=800',
    'pasta.jpg': 'https://images.unsplash.com/photo-1621996346565-e3dbc646d9a9?w=800',
    'steak.jpg': 'https://images.unsplash.com/photo-1588168333986-5078d3ae3976?w=800',
    'fried_rice.jpg': 'https://images.unsplash.com/photo-1603133872878-684f208fb84b?w=800',
    'sushi.jpg': 'https://images.unsplash.com/photo-1579584425555-c3ce17fd4351?w=800',
    'bread.jpg': 'https://images.unsplash.com/photo-1509440159596-0249088772ff?w=800',
    'donut.jpg': 'https://images.unsplash.com/photo-1551024506-0bccd828d307?w=800',
    'cake.jpg': 'https://images.unsplash.com/photo-1578985545062-69928b1d9587?w=800',
    'muffin.jpg': 'https://images.unsplash.com/photo-1607958996333-41aef7caefaa?w=800',
    'cookie.jpg': 'https://images.unsplash.com/photo-1499636136210-6f4ee915583e?w=800',
    'waffle.jpg': 'https://images.unsplash.com/photo-1568051243851-f9b136146e97?w=800',
    'salad.jpg': 'https://images.unsplash.com/photo-1546793665-c74683f339c1?w=800',
    'ice_cream.jpg': 'https://images.unsplash.com/photo-1563805042-7684c019e1cb?w=800',
}

print("=" * 60)
print("🍎 FOOD CLASSIFIER TEST IMAGE DOWNLOADER")
print("=" * 60)
print(f"\n📥 Downloading {len(test_images)} test images...\n")

success_count = 0
failed_count = 0

for i, (filename, url) in enumerate(test_images.items(), 1):
    filepath = os.path.join('test_images', filename)
    
    # Skip if already downloaded
    if os.path.exists(filepath):
        print(f"[{i}/{len(test_images)}] ⏭️  {filename} - Already exists, skipping")
        success_count += 1
        continue
    
    try:
        print(f"[{i}/{len(test_images)}] 📥 Downloading {filename}...", end=' ')
        
        # Set user agent to avoid blocking
        opener = urllib.request.build_opener()
        opener.addheaders = [('User-Agent', 'Mozilla/5.0')]
        urllib.request.install_opener(opener)
        
        urllib.request.urlretrieve(url, filepath)
        print("✅ Success!")
        success_count += 1
        
    except Exception as e:
        print(f"❌ Failed: {str(e)[:50]}...")
        failed_count += 1

print("\n" + "=" * 60)
print("📊 DOWNLOAD SUMMARY")
print("=" * 60)
print(f"✅ Successful: {success_count}/{len(test_images)}")
print(f"❌ Failed: {failed_count}/{len(test_images)}")
print(f"📁 Location: {os.path.abspath('test_images')}")
print("=" * 60)

if success_count > 0:
    print("\n🎉 You can now test your Food Classifier!")
    print("👉 Run: python app.py")
    print("👉 Open: http://localhost:5001")
    print("👉 Upload images from 'test_images' folder\n")
else:
    print("\n⚠️  No images were downloaded.")
    print("💡 Try downloading manually from https://unsplash.com\n")

# List downloaded files
if success_count > 0:
    print("📋 Downloaded images:")
    for filename in sorted(os.listdir('test_images')):
        if filename.endswith(('.jpg', '.jpeg', '.png')):
            size = os.path.getsize(os.path.join('test_images', filename))
            print(f"   • {filename} ({size/1024:.1f} KB)")
