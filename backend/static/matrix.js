window.onload = function () {
    const canvas = document.getElementById("matrix");
    const ctx = canvas.getContext("2d");
  
    // Set canvas to full window size
    let w = (canvas.width = window.innerWidth);
    let h = (canvas.height = window.innerHeight);
  
    // Binary characters for matrix effect
    const chars = "010101010101010101010101010101010100101 010101010101010101010101010101010100101";
    let columns = Math.floor(w / 20) + 1;
    let yPos = Array(columns).fill(0);
  
    // Main animation loop function
    function matrix() {
      // Scrolling effect with slight trail
      ctx.fillStyle = "rgba(0, 0, 0, 0.05)";
      ctx.fillRect(0, 0, w, h);
  
      ctx.fillStyle = "#0f0";
      ctx.font = "15pt monospace";
  
      yPos.forEach((y, index) => {
        const text = chars[Math.floor(Math.random() * chars.length)];
        const x = index * 20;
        ctx.fillText(text, x, y);
  
        // Reset drop to top with small probability after reaching bottom
        if (y > h && Math.random() > 0.975) {
          yPos[index] = 0;
        } else {
          yPos[index] = y + 20;
        }
      });
    }
  
    // Run the matrix animation every 33ms (~30fps)
    setInterval(matrix, 33);
  
    // Adjust canvas size and columns on window resize
    window.addEventListener("resize", () => {
      w = canvas.width = window.innerWidth;
      h = canvas.height = window.innerHeight;
      columns = Math.floor(w / 20) + 1;
      yPos = Array(columns).fill(0);
    });
  };
  