class BoxRecommendationService:

    @staticmethod
    def recommend(order):

        total_weight = 0
        required_length = 0
        required_width = 0
        required_height = 0

        for item in order.items.select_related("product"):

            product = item.product

            total_weight += product.weight * item.quantity

            required_length += product.length * item.quantity
            required_width = max(required_width, product.width)
            required_height = max(required_height, product.height)

        boxes = Box.objects.order_by("cost")

        for box in boxes:

            if total_weight > box.max_weight:
                continue

            if (
                required_length <= box.length and
                required_width <= box.width and
                required_height <= box.height
            ):
                return box

        return None 