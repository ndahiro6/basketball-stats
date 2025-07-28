import { useState } from "react";
import Alert from "./components/Alert";
import Button from "./components/Button";

function App() {
  const [alertVisible, setAlertVisible] = useState(false);
  return (
    <div>
      <Button onClick={() => setAlertVisible(true)} color="danger">
        Click me
      </Button>
      {alertVisible && (
        <Alert onClose={() => setAlertVisible(false)}>
          Stop{" "}
          <span style={{ color: "red", fontWeight: "bold" }}>Everything!!</span>
        </Alert>
      )}
    </div>
  );
}

export default App;
