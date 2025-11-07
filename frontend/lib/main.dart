import 'package:flutter/material.dart';
import 'package:http/http.dart' as http;
import 'dart:convert';
import 'package:speech_to_text/speech_to_text.dart' as stt;
import 'package:flutter_tts/flutter_tts.dart';

void main() {
  runApp(const MaterialApp(
    home: VoiceCalculatorApp(),
    debugShowCheckedModeBanner: false,
  ));
}

class VoiceCalculatorApp extends StatefulWidget {
  const VoiceCalculatorApp({Key? key}) : super(key: key);

  @override
  _VoiceCalculatorAppState createState() => _VoiceCalculatorAppState();
}

class _VoiceCalculatorAppState extends State<VoiceCalculatorApp> {
  final TextEditingController _voicetext = TextEditingController();
  late stt.SpeechToText _speech;
  bool _isListening = false;
  String _lastWords = '';
  final FlutterTts _flutterTts = FlutterTts();

  @override
  void initState() {
    super.initState();
    _speech = stt.SpeechToText();
  }

  @override
  void dispose() {
    _voicetext.dispose();
    super.dispose();
  }

  Future<void> _startListening() async {
    bool available = await _speech.initialize();
    if (available) {
      setState(() => _isListening = true);
      _speech.listen(
        onResult: (val) {
          setState(() {
            _lastWords = val.recognizedWords;
            _voicetext.text = _lastWords;
          });
        },
      );
    }
  }

  Future<void> _stopListening() async {
    await _speech.stop();
    setState(() => _isListening = false);
    if (_voicetext.text.isNotEmpty) {
      _sendText(_voicetext.text); // auto-send after stop
    }
  }

  Future<void> _speak(String text) async {
    await _flutterTts.speak(text);
  }

  Future<void> _sendText(String text) async {
    final urlText = "http://192.168.31.129:5000/api?text=" + Uri.encodeComponent(text);

    try {
      final response =
          await http.get(Uri.parse(urlText)).timeout(const Duration(seconds: 10));

      String answer = response.body;
      try {
        final jsonData = jsonDecode(answer);
        if (jsonData is Map && jsonData.containsKey('answer')) {
          answer = jsonData['answer'].toString();
        }
      } catch (_) {}

      await _showResultDialog(answer);
      await _speak(answer);
    } catch (e) {
      await _showResultDialog("Error: could not reach backend");
    }
  }

  Future<void> _showResultDialog(String answer) async {
    return showDialog<void>(
      context: context,
      builder: (BuildContext context) {
        return AlertDialog(
          title: const Text('Result!'),
          content: Text(answer),
          actions: <Widget>[
            TextButton(
              child: const Text('OK'),
              onPressed: () => Navigator.of(context).pop(),
            ),
          ],
        );
      },
    );
  }

  @override
  Widget build(BuildContext context) {
    final Size size = MediaQuery.of(context).size;
    return Scaffold(
      body: Container(
        width: double.infinity,
        height: double.infinity,
        decoration: const BoxDecoration(
          gradient: LinearGradient(
            colors: [Color(0xff0b1b5a), Color(0xff1a2a6c), Color(0xff2b5bdc)],
            begin: Alignment.topLeft,
            end: Alignment.bottomRight,
          ),
        ),
        padding: const EdgeInsets.symmetric(horizontal: 20, vertical: 40),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.center,
          children: [
            const SizedBox(height: 10),
            const Text(
              'VOICE CALCULATOR',
              style: TextStyle(
                color: Colors.white,
                fontSize: 28,
                fontWeight: FontWeight.bold,
                letterSpacing: 1.5,
              ),
            ),
            const SizedBox(height: 16),
            SizedBox(
              width: size.width * 0.5,
              height: size.width * 0.5,
              child: Image.asset(
                'assets/images/logo.jpg',
                fit: BoxFit.contain,
                errorBuilder: (ctx, _, __) =>
                    const Icon(Icons.calculate, color: Colors.white, size: 64),
              ),
            ),
            const SizedBox(height: 20),

            // Input field
            TextField(
              controller: _voicetext,
              style: const TextStyle(color: Colors.white),
              decoration: const InputDecoration(
                labelText: 'Spoken Words',
                labelStyle: TextStyle(color: Colors.white70),
                enabledBorder: OutlineInputBorder(
                  borderSide: BorderSide(color: Colors.white38),
                ),
                focusedBorder: OutlineInputBorder(
                  borderSide: BorderSide(color: Colors.white),
                ),
                hintText: 'Tap mic to speak or type here',
                hintStyle: TextStyle(color: Colors.white38),
              ),
            ),

            const SizedBox(height: 20),

            // Buttons row
            Row(
              mainAxisAlignment: MainAxisAlignment.spaceEvenly,
              children: [
                FloatingActionButton(
                  backgroundColor:
                      _isListening ? Colors.redAccent : Colors.blueAccent,
                  onPressed: _isListening ? _stopListening : _startListening,
                  child: Icon(
                    _isListening ? Icons.mic : Icons.mic_none,
                    color: Colors.white,
                  ),
                ),
                ElevatedButton(
                  onPressed: () => _sendText(_voicetext.text),
                  style: ElevatedButton.styleFrom(
                    backgroundColor: Colors.white24,
                    padding:
                        const EdgeInsets.symmetric(horizontal: 30, vertical: 15),
                    shape: RoundedRectangleBorder(
                      borderRadius: BorderRadius.circular(20),
                    ),
                  ),
                  child: const Text(
                    "Calculate",
                    style: TextStyle(color: Colors.white, fontSize: 18),
                  ),
                ),
              ],
            ),
          ],
        ),
      ),
    );
  }
}
