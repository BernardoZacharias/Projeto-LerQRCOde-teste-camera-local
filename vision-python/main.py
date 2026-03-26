import cv2

# Inicializa o detector de QR Code
detector = cv2.QRCodeDetector()

# Abre a webcam padrão do computador
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Erro: não foi possível abrir a câmera.")
    exit()

print("Câmera aberta. Pressione ESC para sair.")

while True:
    ret, frame = cap.read()

    if not ret:
        print("Erro ao capturar frame da câmera.")
        break

    # Detecta e decodifica QR Code
    data, points, _ = detector.detectAndDecode(frame)

    # Se encontrou QR Code
    if data:
        print("QR Code lido:", data)

        # Desenha o contorno do QR na imagem
        if points is not None:
            points = points.astype(int)
            for i in range(len(points[0])):
                pt1 = tuple(points[0][i])
                pt2 = tuple(points[0][(i + 1) % len(points[0])])
                cv2.line(frame, pt1, pt2, (0, 255, 0), 2)



        # Escreve o texto do QR na tela
        cv2.putText(
            frame,
            f"QR: {data}",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 255, 0),
            2
        )

    cv2.imshow("Leitor de QR Code", frame)

    # ESC para sair
    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()