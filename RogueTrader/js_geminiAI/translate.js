import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({
  apiKey: "key"
});

async function main() {
  var text = '한글로 번역해줘'
  const response = await ai.models.generateContent({
    model: "gemini-2.5-flash",
    contents:"When the {g|f:1e22c265a12744cc95a03d26b6c3cef9}obstructed{/g} effect is removed from an enemy, the cyber-eagle inflicts {g|f:33657ab5631f4050ba28135dc4ec60ff}triumph over flesh{/g} on that enemy."+text,
  });
  console.log(response.text);
}

await main();