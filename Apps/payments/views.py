#POST /payments/paypal/create/ – cria order no PayPal e devolve approval_url.
#POST /payments/paypal/webhook/ – PayPal chama, tu confirmas e marcas Order como PAID.