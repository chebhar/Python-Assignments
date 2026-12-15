# Karnataka Rajyotsava -- GenAI Assignment Prompts

This document contains the SCALE-based JSON prompt used for the Google
Flow presentation video and three separate image-generation prompts for
the Karnataka Rajyotsava theme.

## 1. Video-generation prompt used with Google Flow

``` json
{
  "project": {
    "title": "Karnataka Rajyotsava - Celebrating Kannada Pride",
    "purpose": "Create a culturally authentic presentation video celebrating Karnataka Rajyotsava on November 1.",
    "duration": "45-60 seconds",
    "format": "16:9 landscape",
    "language": "Kannada"
  },
  "SCALE": {
    "subject": {
      "primary": "Karnataka Rajyotsava celebration",
      "elements": [
        "Karnataka state flag in red and yellow",
        "Kannada cultural performers",
        "Traditional Yakshagana artists",
        "Dollu Kunitha folk dancers",
        "Kannada literary heritage",
        "Traditional Mysore silk sarees",
        "Hampi architectural monuments",
        "Kannada people celebrating their cultural identity"
      ],
      "message": "Unity, cultural pride, heritage, and love for the Kannada language"
    },
    "composition": {
      "scene_structure": [
        "Opening with the Karnataka red and yellow flag waving proudly",
        "Transition to the magnificent heritage architecture of Hampi",
        "Showcase traditional Kannada folk dances and music",
        "Feature Mysore Dasara-inspired cultural celebrations",
        "Showcase Kannada literature, traditional attire, and local art",
        "Conclude with a grand Karnataka Rajyotsava celebration"
      ],
      "visual_hierarchy": "The Karnataka flag and cultural identity should remain the central focus.",
      "transitions": "Smooth cinematic transitions between cultural scenes",
      "text_overlay": [
        "ಕನ್ನಡವೇ ಸತ್ಯ, ಕನ್ನಡವೇ ನಿತ್ಯ",
        "ಕರ್ನಾಟಕ ರಾಜ್ಯೋತ್ಸವದ ಶುಭಾಶಯಗಳು"
      ]
    },
    "angle": {
      "camera_angles": [
        "Wide aerial shots of Hampi monuments",
        "Low-angle shot of the Karnataka flag waving",
        "Eye-level shots of folk dancers performing",
        "Close-up shots of traditional jewellery, costumes, and musical instruments",
        "Wide shots of people celebrating together"
      ],
      "camera_movement": "Slow cinematic pans, smooth zoom-ins, and gentle tracking shots"
    },
    "location": {
      "primary": "Karnataka, India",
      "landmarks": [
        "Hampi",
        "Mysore Palace",
        "Vidhana Soudha, Bengaluru",
        "Badami cave temples"
      ],
      "cultural_settings": [
        "Traditional Kannada village environment",
        "Cultural festival grounds",
        "Heritage monuments",
        "Traditional folk performance stages"
      ],
      "authenticity": "Use recognizable Karnataka architecture, regional costumes, and authentic cultural traditions."
    },
    "esthetic": {
      "visual_style": "Cinematic, vibrant, documentary-style cultural presentation",
      "color_palette": [
        "Karnataka flag red",
        "Karnataka flag yellow",
        "Earthy brown",
        "Traditional gold"
      ],
      "lighting": "Warm golden-hour lighting with natural festive illumination",
      "mood": "Proud, emotional, celebratory, inspiring, and patriotic",
      "music": "Traditional Kannada folk instrumental music with drums and regional instruments",
      "quality": "High-resolution, realistic visuals, smooth motion, consistent visual style",
      "avoid": [
        "Generic Indian festival imagery",
        "Incorrect regional costumes",
        "Misrepresented Karnataka landmarks",
        "Distorted Kannada lettering",
        "Unrelated state flags or cultural symbols",
        "Unrealistic human faces and movements"
      ]
    }
  },
  "output": {
    "type": "Presentation video",
    "aspect_ratio": "16:9",
    "resolution": "1080p",
    "ending_text": "ಸಿರಿಗನ್ನಡಂ ಗೆಲ್ಗೆ! ಸಿರಿಗನ್ನಡಂ ಬಾಳ್ಗೆ!",
    "overall_goal": "Create an engaging visual celebration of Karnataka's language, culture, history, and heritage."
  }
}
```

## 2. Three image-generation prompts

### Image 1 -- Karnataka identity and landmarks

``` text
Create a culturally authentic, cinematic image celebrating Karnataka Rajyotsava. Show the Karnataka red-and-yellow flag waving prominently in the foreground, with Vidhana Soudha in Bengaluru in the background. Use warm golden-hour lighting, festive flowers, and a proud celebratory atmosphere. Use realistic Karnataka architecture and a rich red, yellow, and gold color palette. Landscape composition, high detail. Avoid incorrect flag designs, distorted architecture, and garbled text. Leave some clear space for a Kannada greeting to be added separately.
```

### Image 2 -- Kannada folk art and traditions

``` text
Create a vibrant, culturally authentic image celebrating Karnataka's traditional performing arts. Feature a Yakshagana performer in an elaborate traditional costume and headgear, accompanied by Dollu Kunitha folk drummers in coordinated traditional attire. Show expressive movement, traditional percussion instruments, and a festive cultural-performance setting. Use rich reds, yellows, greens, and gold, with realistic costumes and natural human proportions. Cinematic lighting, detailed textures, dynamic composition. Avoid mixing in unrelated regional dance forms or costumes.
```

### Image 3 -- Karnataka's historical heritage

``` text
Create a cinematic image celebrating Karnataka's historical heritage. Feature the iconic stone chariot and ancient Vijaya Vittala Temple surroundings at Hampi, with the distinctive rocky landscape in the background. Include a subtle visual reference to Mysore Palace as a secondary heritage element only if the composition allows it. Use warm sunset lighting, earthy stone colors, and a sense of history and pride. Realistic architecture, high detail, landscape composition. Avoid combining landmarks in a way that suggests they are physically located at the same site.
```

## 3. SCALE framework reference

  -----------------------------------------------------------------------
  SCALE element           Meaning                 Example from this
                                                  assignment
  ----------------------- ----------------------- -----------------------
  Subject                 What should appear in   Karnataka flag,
                          the visual              Yakshagana, Hampi

  Composition             How the elements and    Opening, cultural
                          scenes are arranged     scenes, grand finale

  Angle                   How the scene is viewed Aerial, low-angle,
                          or filmed               eye-level, close-up

  Location                Where the scene takes   Hampi, Mysore Palace,
                          place                   Vidhana Soudha

  Esthetic                The visual style and    Cinematic, vibrant,
                          mood                    warm, celebratory
  -----------------------------------------------------------------------

## 4. Suggested experiment notes

Record what the generation tool actually produces rather than assuming
every instruction will be followed.

-   **Tool used for video:** Google Flow.
-   **Video prompt approach:** The complete SCALE JSON prompt was pasted
    into Google Flow.
-   **Video observation:** The generated video was shorter than the
    requested 45--60 seconds. This is an example of a generation
    constraint that should be documented.
-   **Image approach:** Use the three separate prompts above to generate
    distinct images for identity, folk culture, and heritage.
-   **Learning:** JSON organizes the prompt into clearly defined fields.
    It makes individual decisions easier to identify and change, but it
    does not guarantee that the generative model will follow every
    instruction exactly.

## 5. Suggested submission checklist

-   [ ] Reusable SCALE-based JSON template
-   [ ] Three Karnataka-themed images
-   [ ] One short Karnataka Rajyotsava presentation video
-   [ ] Brief observations comparing the prompt instructions with the
    generated results
