class Legend {
  final String title;
  final String location;
  final String description;
  final String imageUrl;
  bool isFavorite;

  Legend({
    required this.title,
    required this.location,
    required this.description,
    required this.imageUrl,
    this.isFavorite = false,
  });
}
