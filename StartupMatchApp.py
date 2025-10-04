import React, { useState } from 'react';
import { Heart, X, Users, Briefcase, MapPin, Star, MessageCircle, Zap, Home, User, Filter, DollarSign, Clock, TrendingUp, Award, Send, ArrowLeft, Search, Calendar, CheckCircle } from 'lucide-react';

const StartupMatchApp = () => {
  const [currentPage, setCurrentPage] = useState('discover'); // 'discover', 'matches', 'profile', 'chat'
  const [viewMode, setViewMode] = useState('student'); // 'student' or 'startup'
  const [currentIndex, setCurrentIndex] = useState(0);
  const [matches, setMatches] = useState([
    {
      id: 1,
      name: "TechFlow AI",
      tagline: "Building the future of workflow automation",
      image: "🚀",
      lastMessage: "Great to connect! When can you start?",
      unread: 2
    },
    {
      id: 4,
      name: "CloudSync",
      tagline: "Cloud infrastructure made simple",
      image: "☁️",
      lastMessage: "We'd love to discuss the role further",
      unread: 0
    }
  ]);
  const [selectedMatch, setSelectedMatch] = useState(null);
  const [showMatch, setShowMatch] = useState(false);
  const [swipeDirection, setSwipeDirection] = useState(null);
  const [showFilters, setShowFilters] = useState(false);

  // Comprehensive startup data
  const startups = [
    {
      id: 1,
      name: "TechFlow AI",
      tagline: "Building the future of workflow automation",
      description: "We're revolutionizing how businesses handle their workflows using cutting-edge AI. Our platform helps companies automate repetitive tasks, saving 40% of employee time on average.",
      longDescription: "Founded in 2023, TechFlow AI has already secured $2M in seed funding from top VCs. We're growing rapidly and looking for talented students to join our engineering, design, and marketing teams. You'll work directly with our founding team, get equity, and gain invaluable startup experience.",
      stage: "Seed Stage",
      funding: "$2M Raised",
      size: "8 people",
      founded: "2023",
      roles: [
        {
          title: "Full-stack Developer",
          type: "Part-time",
          duration: "3-6 months",
          compensation: "$20-25/hr + equity",
          description: "Build features for our React/Node.js platform"
        },
        {
          title: "UI/UX Designer",
          type: "Part-time",
          duration: "Flexible",
          compensation: "$18-22/hr + equity",
          description: "Design intuitive interfaces for our workflow automation tools"
        },
        {
          title: "Marketing Intern",
          type: "Part-time",
          duration: "3 months",
          compensation: "$15-18/hr",
          description: "Help grow our social media presence and create content"
        }
      ],
      skills: ["React", "Node.js", "Python", "Figma", "TypeScript"],
      location: "Phoenix, AZ",
      remote: "Hybrid (3 days in office)",
      industry: "AI/SaaS",
      website: "techflow.ai",
      benefits: ["Equity options", "Flexible hours", "Mentorship", "Free lunch"],
      image: "🚀",
      color: "from-blue-500 to-purple-600",
      founders: ["Sarah Chen - Ex-Google PM", "Mike Johnson - Stanford CS"],
      culture: ["Fast-paced", "Learning-focused", "Collaborative"],
      recentNews: "Just closed $2M seed round led by Accel Partners"
    },
    {
      id: 2,
      name: "GreenCart",
      tagline: "Sustainable grocery delivery platform",
      description: "Making sustainable shopping accessible to everyone. We partner with 50+ local farms to deliver fresh, organic, eco-friendly products directly to your door within 2 hours.",
      longDescription: "GreenCart is on a mission to reduce food waste and carbon emissions while supporting local farmers. We've delivered over 100,000 orders and are expanding to 3 new cities this year. Join us in making a real environmental impact!",
      stage: "Series A",
      funding: "$8M Raised",
      size: "25 people",
      founded: "2021",
      roles: [
        {
          title: "Operations Coordinator",
          type: "Part-time",
          duration: "4-6 months",
          compensation: "$17-20/hr",
          description: "Coordinate delivery logistics and farmer partnerships"
        },
        {
          title: "Mobile Developer (React Native)",
          type: "Part-time",
          duration: "6+ months",
          compensation: "$25-30/hr + equity",
          description: "Improve our iOS and Android apps"
        },
        {
          title: "Social Media Manager",
          type: "Part-time",
          duration: "Flexible",
          compensation: "$16-19/hr",
          description: "Create engaging content showcasing our sustainability mission"
        }
      ],
      skills: ["React Native", "Logistics", "Social Media", "Operations", "Sustainability"],
      location: "Phoenix, AZ",
      remote: "In-office",
      industry: "Food Tech/Sustainability",
      website: "greencart.com",
      benefits: ["Free groceries", "Climate impact", "Leadership training", "Flexible schedule"],
      image: "🌱",
      color: "from-green-500 to-emerald-600",
      founders: ["Emma Davis - Ex-Whole Foods Exec", "James Liu - Supply Chain Expert"],
      culture: ["Mission-driven", "Sustainable", "Community-focused"],
      recentNews: "Expanded to Tucson, 10K+ active users"
    },
    {
      id: 3,
      name: "EduVerse",
      tagline: "Immersive VR learning experiences",
      description: "We're transforming education through virtual reality. Students can explore ancient Rome, dissect virtual frogs, or practice surgery - all in immersive VR.",
      longDescription: "EduVerse has partnered with 200+ schools nationwide. Our VR platform makes learning engaging and accessible. We're backed by leading EdTech investors and growing our team rapidly.",
      stage: "Pre-Seed",
      funding: "$500K Raised",
      size: "5 people",
      founded: "2024",
      roles: [
        {
          title: "3D Artist/Designer",
          type: "Part-time",
          duration: "3-4 months",
          compensation: "$20-24/hr + equity",
          description: "Create 3D models and environments for VR lessons"
        },
        {
          title: "Unity Developer",
          type: "Part-time",
          duration: "6+ months",
          compensation: "$22-28/hr + equity",
          description: "Build interactive VR experiences in Unity"
        },
        {
          title: "Education Content Creator",
          type: "Part-time",
          duration: "Flexible",
          compensation: "$15-18/hr",
          description: "Develop curriculum and lesson plans for VR modules"
        }
      ],
      skills: ["Unity", "Blender", "C#", "3D Modeling", "VR Development"],
      location: "Phoenix, AZ",
      remote: "Hybrid (2 days in office)",
      industry: "EdTech/VR",
      website: "eduverse.io",
      benefits: ["VR equipment", "Education impact", "Portfolio building", "Rapid growth"],
      image: "🎓",
      color: "from-purple-500 to-pink-600",
      founders: ["Dr. Rachel Kim - Former Professor", "Tom Anderson - VR Pioneer"],
      culture: ["Innovative", "Education-focused", "Cutting-edge tech"],
      recentNews: "Partnership with Arizona schools announced"
    },
    {
      id: 4,
      name: "HealthHub",
      tagline: "Mental wellness for Gen Z",
      description: "A mental health platform designed specifically for young adults. Anonymous peer support, licensed therapists on-demand, and AI-powered mood tracking.",
      longDescription: "HealthHub makes mental health care accessible and stigma-free. With 50K+ active users and partnerships with 10 universities, we're changing how Gen Z approaches mental wellness.",
      stage: "Seed Stage",
      funding: "$1.5M Raised",
      size: "12 people",
      founded: "2023",
      roles: [
        {
          title: "Frontend Developer",
          type: "Part-time",
          duration: "4-6 months",
          compensation: "$20-25/hr + equity",
          description: "Build responsive web interfaces for our platform"
        },
        {
          title: "Content Writer",
          type: "Part-time",
          duration: "Flexible",
          compensation: "$16-20/hr",
          description: "Create mental health content and resources"
        }
      ],
      skills: ["React", "Mental Health", "Content Writing", "UX Design"],
      location: "Phoenix, AZ",
      remote: "Remote-first",
      industry: "HealthTech",
      website: "healthhub.app",
      benefits: ["Mental health days", "Free therapy", "Remote work", "Mission-driven"],
      image: "💚",
      color: "from-teal-500 to-cyan-600",
      founders: ["Lisa Patel - Clinical Psychologist", "Kevin Zhang - Health Tech Entrepreneur"],
      culture: ["Empathetic", "Supportive", "Mental health first"],
      recentNews: "50K users milestone reached"
    },
    {
      id: 5,
      name: "CodeCraft Academy",
      tagline: "Learn to code by building real products",
      description: "An online coding bootcamp with a twist - students build real products for real startups while learning. 85% job placement rate.",
      longDescription: "CodeCraft pairs students with startups to work on real projects. You learn by doing, build your portfolio, and often get hired by the companies you work with.",
      stage: "Series A",
      funding: "$5M Raised",
      size: "18 people",
      founded: "2022",
      roles: [
        {
          title: "Curriculum Developer",
          type: "Part-time",
          duration: "6+ months",
          compensation: "$22-26/hr",
          description: "Create coding lessons and project-based learning materials"
        },
        {
          title: "Student Success Coach",
          type: "Part-time",
          duration: "Flexible",
          compensation: "$18-22/hr",
          description: "Mentor students through their coding journey"
        }
      ],
      skills: ["JavaScript", "Python", "Teaching", "Curriculum Design"],
      location: "Phoenix, AZ",
      remote: "Remote",
      industry: "EdTech",
      website: "codecraft.academy",
      benefits: ["Free courses", "Teaching experience", "Remote work", "Impact lives"],
      image: "💻",
      color: "from-indigo-500 to-blue-600",
      founders: ["Marcus Williams - Coding Bootcamp Pioneer"],
      culture: ["Educational", "Student-first", "Practical learning"],
      recentNews: "Partnership with Microsoft announced"
    }
  ];

  // Comprehensive student data
  const students = [
    {
      id: 1,
      name: "Alex Chen",
      major: "Computer Science",
      year: "Junior",
      university: "Arizona State University",
      gpa: "3.8",
      bio: "Passionate full-stack developer with a love for AI and machine learning. I've built several web applications and am looking to gain hands-on startup experience.",
      projects: [
        { name: "TaskMaster Pro", description: "Task management app with 1K+ users", tech: ["React", "Firebase"] },
        { name: "PredictStock", description: "ML-powered stock predictor", tech: ["Python", "TensorFlow"] },
        { name: "EcoTracker", description: "Carbon footprint calculator", tech: ["React Native"] }
      ],
      skills: ["JavaScript", "Python", "React", "Node.js", "TensorFlow", "MongoDB", "Git"],
      interests: ["AI/ML", "Web Development", "Startups", "Open Source"],
      availability: "15-20 hrs/week",
      lookingFor: ["Software Engineering", "AI/ML", "Full-stack Development"],
      experience: "2 years coding, 1 internship at local tech company",
      github: "github.com/alexchen",
      portfolio: "alexchen.dev",
      image: "👨‍💻",
      color: "from-cyan-500 to-blue-600",
      languages: ["English", "Mandarin"],
      achievements: ["Dean's List", "Hackathon Winner", "Research Assistant"]
    },
    {
      id: 2,
      name: "Sarah Martinez",
      major: "Graphic Design",
      year: "Senior",
      university: "Arizona State University",
      gpa: "3.9",
      bio: "Award-winning designer specializing in UI/UX and brand identity. I believe great design can change the world, one pixel at a time.",
      projects: [
        { name: "Rebrand: Local Coffee Shop", description: "Complete brand redesign", tech: ["Figma", "Illustrator"] },
        { name: "MindfulApp UI", description: "Meditation app interface", tech: ["Figma", "Sketch"] },
        { name: "Phoenix Art Festival", description: "Event branding & materials", tech: ["Adobe Suite"] }
      ],
      skills: ["Figma", "Adobe XD", "Illustrator", "Photoshop", "Prototyping", "User Research", "Branding"],
      interests: ["UI/UX Design", "Branding", "Product Design", "Sustainability"],
      availability: "20-25 hrs/week",
      lookingFor: ["UI/UX Design", "Product Design", "Brand Designer"],
      experience: "3 years freelance design, worked with 15+ clients",
      portfolio: "sarahdesigns.co",
      behance: "behance.net/sarahmartinez",
      image: "🎨",
      color: "from-pink-500 to-rose-600",
      languages: ["English", "Spanish"],
      achievements: ["AIGA Design Award", "Featured in Design Weekly", "Student Council President"]
    },
    {
      id: 3,
      name: "Jordan Lee",
      major: "Marketing",
      year: "Sophomore",
      university: "University of Arizona",
      gpa: "3.7",
      bio: "Digital marketing enthusiast with a proven track record in social media growth. Grew my personal brand to 50K+ followers and helped 5+ small businesses 3x their engagement.",
      projects: [
        { name: "GrowLocal Campaign", description: "Helped local business get 10K followers", tech: ["Instagram", "TikTok"] },
        { name: "Viral Content Series", description: "5M+ views across platforms", tech: ["Video editing", "Analytics"] },
        { name: "SEO Optimization", description: "Improved website traffic by 200%", tech: ["Google Analytics", "SEO"] }
      ],
      skills: ["Social Media Marketing", "Content Creation", "SEO", "Google Analytics", "Copywriting", "Video Editing"],
      interests: ["Digital Marketing", "Content Creation", "Growth Hacking", "Personal Branding"],
      availability: "10-15 hrs/week",
      lookingFor: ["Social Media Manager", "Marketing Intern", "Content Creator"],
      experience: "2 years freelance marketing, managed campaigns for 8+ clients",
      instagram: "@jordanleeco",
      image: "📱",
      color: "from-orange-500 to-red-600",
      languages: ["English", "Korean"],
      achievements: ["50K+ Instagram followers", "Marketing Club VP", "Content Award Winner"]
    },
    {
      id: 4,
      name: "Maya Patel",
      major: "Business Analytics",
      year: "Junior",
      university: "Arizona State University",
      gpa: "3.9",
      bio: "Data-driven problem solver who loves turning numbers into actionable insights. Experienced in SQL, Python, and data visualization.",
      projects: [
        { name: "Sales Forecasting Model", description: "Built predictive model with 92% accuracy", tech: ["Python", "Pandas"] },
        { name: "Customer Analytics Dashboard", description: "Interactive Tableau dashboard", tech: ["Tableau", "SQL"] },
        { name: "A/B Testing Framework", description: "Statistical testing tool", tech: ["Python", "Statistics"] }
      ],
      skills: ["Python", "SQL", "Tableau", "Excel", "R", "Statistics", "Data Visualization"],
      interests: ["Data Analytics", "Business Intelligence", "Statistics", "Product Analytics"],
      availability: "15-20 hrs/week",
      lookingFor: ["Data Analyst", "Business Analyst", "Analytics Intern"],
      experience: "1 year data analyst intern, multiple analytics projects",
      linkedin: "linkedin.com/in/mayapatel",
      image: "📊",
      color: "from-violet-500 to-purple-600",
      languages: ["English", "Hindi", "Gujarati"],
      achievements: ["Dean's List", "Analytics Competition Winner", "Research Publication"]
    }
  ];

  const currentProfiles = viewMode === 'student' ? startups : students;
  const currentProfile = currentProfiles[currentIndex];

  const handleSwipe = (direction) => {
    setSwipeDirection(direction);
    
    setTimeout(() => {
      if (direction === 'right') {
        // Simulate match (40% chance for demo)
        if (Math.random() > 0.6) {
          setMatches([...matches, { ...currentProfile, lastMessage: "You matched!", unread: 1 }]);
          setShowMatch(true);
          setTimeout(() => setShowMatch(false), 2500);
        }
      }
      
      if (currentIndex < currentProfiles.length - 1) {
        setCurrentIndex(currentIndex + 1);
      } else {
        setCurrentIndex(0);
      }
      
      setSwipeDirection(null);
    }, 300);
  };

  const toggleViewMode = () => {
    setViewMode(viewMode === 'student' ? 'startup' : 'student');
    setCurrentIndex(0);
  };

  // Discover Page Component
  const DiscoverPage = () => (
    <div>
      {/* Header */}
      <div className="bg-gradient-to-r from-purple-600 to-blue-600 p-6 rounded-b-3xl mb-6 shadow-lg">
        <div className="flex items-center justify-between mb-4">
          <div className="flex items-center gap-3">
            <Zap className="w-8 h-8 text-yellow-300" />
            <h1 className="text-3xl font-bold text-white">Phoenix Match</h1>
          </div>
          <button
            onClick={() => setShowFilters(!showFilters)}
            className="bg-white bg-opacity-20 backdrop-blur-lg text-white p-2 rounded-full hover:bg-opacity-30"
          >
            <Filter className="w-5 h-5" />
          </button>
        </div>
        
        <button
          onClick={toggleViewMode}
          className="bg-white bg-opacity-20 backdrop-blur-lg text-white px-5 py-2 rounded-full hover:bg-opacity-30 transition-all text-sm font-medium"
        >
          {viewMode === 'student' ? '🚀 Browsing Startups' : '👨‍💻 Browsing Students'}
        </button>
      </div>

      {/* Filters */}
      {showFilters && (
        <div className="bg-white rounded-2xl p-4 mb-4 shadow-lg mx-4">
          <h3 className="font-bold mb-3">Filters</h3>
          <div className="space-y-2">
            <button className="w-full text-left px-3 py-2 bg-purple-50 rounded-lg text-sm">
              🏢 Industry: All
            </button>
            <button className="w-full text-left px-3 py-2 bg-purple-50 rounded-lg text-sm">
              💰 Compensation: Any
            </button>
            <button className="w-full text-left px-3 py-2 bg-purple-50 rounded-lg text-sm">
              📍 Location: Phoenix
            </button>
          </div>
        </div>
      )}

      {/* Card Stack */}
      <div className="relative h-[560px] mb-6 px-4">
        {/* Background cards */}
        <div className="absolute inset-0 bg-gray-200 rounded-3xl transform scale-95 opacity-50"></div>
        <div className="absolute inset-0 bg-gray-100 rounded-3xl transform scale-97 opacity-70"></div>
        
        {/* Main Card */}
        <div 
          className={`absolute inset-0 bg-white rounded-3xl shadow-2xl overflow-hidden transition-all duration-300 ${
            swipeDirection === 'left' ? 'transform -translate-x-full -rotate-12 opacity-0' :
            swipeDirection === 'right' ? 'transform translate-x-full rotate-12 opacity-0' :
            ''
          }`}
        >
          {/* Profile Header */}
          <div className={`h-40 bg-gradient-to-br ${currentProfile.color} flex items-center justify-center relative`}>
            <div className="text-7xl">{currentProfile.image}</div>
            {viewMode === 'student' && (
              <div className="absolute top-3 right-3 bg-white bg-opacity-90 px-3 py-1 rounded-full text-xs font-bold text-gray-800">
                {currentProfile.stage}
              </div>
            )}
          </div>

          {/* Profile Content - Scrollable */}
          <div className="p-5 overflow-y-auto h-[calc(100%-160px)]">
            {/* Name and Title */}
            <div className="mb-4">
              <h2 className="text-2xl font-bold text-gray-900">{currentProfile.name}</h2>
              <p className="text-purple-600 font-semibold">
                {viewMode === 'student' ? currentProfile.tagline : `${currentProfile.major} • ${currentProfile.year}`}
              </p>
              <div className="flex items-center gap-2 text-gray-600 text-sm mt-1">
                <MapPin className="w-4 h-4" />
                <span>{viewMode === 'student' ? currentProfile.location : currentProfile.university}</span>
              </div>
            </div>

            {/* Description */}
            <p className="text-gray-700 mb-4 leading-relaxed text-sm">
              {currentProfile.description}
            </p>

            {viewMode === 'student' ? (
              <>
                {/* Key Stats */}
                <div className="grid grid-cols-3 gap-3 mb-4">
                  <div className="bg-purple-50 p-3 rounded-xl text-center">
                    <Users className="w-5 h-5 text-purple-600 mx-auto mb-1" />
                    <p className="text-xs font-bold text-gray-900">{currentProfile.size}</p>
                    <p className="text-xs text-gray-600">Team</p>
                  </div>
                  <div className="bg-blue-50 p-3 rounded-xl text-center">
                    <DollarSign className="w-5 h-5 text-blue-600 mx-auto mb-1" />
                    <p className="text-xs font-bold text-gray-900">{currentProfile.funding}</p>
                    <p className="text-xs text-gray-600">Raised</p>
                  </div>
                  <div className="bg-green-50 p-3 rounded-xl text-center">
                    <TrendingUp className="w-5 h-5 text-green-600 mx-auto mb-1" />
                    <p className="text-xs font-bold text-gray-900">{currentProfile.industry}</p>
                    <p className="text-xs text-gray-600">Industry</p>
                  </div>
                </div>

                {/* Open Positions */}
                <div className="mb-4">
                  <h3 className="text-sm font-bold text-gray-900 mb-2 flex items-center gap-2">
                    <Briefcase className="w-4 h-4" />
                    Open Positions ({currentProfile.roles.length})
                  </h3>
                  {currentProfile.roles.map((role, idx) => (
                    <div key={idx} className="bg-gradient-to-r from-green-50 to-emerald-50 p-3 rounded-xl mb-2 border border-green-100">
                      <div className="flex items-start justify-between mb-1">
                        <p className="font-bold text-gray-900 text-sm">{role.title}</p>
                        <span className="bg-green-600 text-white text-xs px-2 py-1 rounded-full">
                          {role.type}
                        </span>
                      </div>
                      <p className="text-xs text-gray-600 mb-2">{role.description}</p>
                      <div className="flex items-center justify-between text-xs">
                        <span className="text-green-700 font-semibold flex items-center gap-1">
                          <DollarSign className="w-3 h-3" />
                          {role.compensation}
                        </span>
                        <span className="text-gray-600 flex items-center gap-1">
                          <Clock className="w-3 h-3" />
                          {role.duration}
                        </span>
                      </div>
                    </div>
                  ))}
                </div>

                {/* Skills Looking For */}
                <div className="mb-4">
                  <h3 className="text-sm font-bold text-gray-900 mb-2 flex items-center gap-2">
                    <Star className="w-4 h-4" />
                    Skills We Need
                  </h3>
                  <div className="flex flex-wrap gap-2">
                    {currentProfile.skills.map((skill, idx) => (
                      <span key={idx} className="bg-purple-100 text-purple-700 px-3 py-1 rounded-full text-xs font-medium">
                        {skill}
                      </span>
                    ))}
                  </div>
                </div>

                {/* Benefits */}
                <div className="mb-4">
                  <h3 className="text-sm font-bold text-gray-900 mb-2">✨ Benefits</h3>
                  <div className="grid grid-cols-2 gap-2">
                    {currentProfile.benefits.map((benefit, idx) => (
                      <div key={idx} className="flex items-center gap-2 text-xs text-gray-700">
                        <CheckCircle className="w-3 h-3 text-green-600" />
                        {benefit}
                      </div>
                    ))}
                  </div>
                </div>

                {/* Culture */}
                <div className="mb-4">
                  <h3 className="text-sm font-bold text-gray-900 mb-2">🎯 Culture</h3>
                  <div className="flex flex-wrap gap-2">
                    {currentProfile.culture.map((trait, idx) => (
                      <span key={idx} className="bg-blue-100 text-blue-700 px-3 py-1 rounded-full text-xs">
                        {trait}
                      </span>
                    ))}
                  </div>
                </div>

                {/* Recent News */}
                {currentProfile.recentNews && (
                  <div className="bg-yellow-50 p-3 rounded-xl border border-yellow-200">
                    <p className="text-xs font-bold text-yellow-900 mb-1">📰 Recent News</p>
                    <p className="text-xs text-yellow-800">{currentProfile.recentNews}</p>
                  </div>
                )}
              </>
            ) : (
              <>
                {/* Student Stats */}
                <div className="grid grid-cols-2 gap-3 mb-4">
                  <div className="bg-blue-50 p-3 rounded-xl">
                    <p className="text-xs text-blue-600 font-bold mb-1">GPA</p>
                    <p className="text-lg font-bold text-gray-900">{currentProfile.gpa}</p>
                  </div>
                  <div className="bg-purple-50 p-3 rounded-xl">
                    <p className="text-xs text-purple-600 font-bold mb-1">AVAILABILITY</p>
                    <p className="text-sm font-bold text-gray-900">{currentProfile.availability}</p>
                  </div>
                </div>

                {/* Projects */}
                <div className="mb-4">
                  <h3 className="text-sm font-bold text-gray-900 mb-2 flex items-center gap-2">
                    <Star className="w-4 h-4" />
                    Featured Projects
                  </h3>
                  {currentProfile.projects.map((project, idx) => (
                    <div key={idx} className="bg-gradient-to-r from-purple-50 to-pink-50 p-3 rounded-xl mb-2 border border-purple-100">
                      <p className="font-bold text-gray-900 text-sm">{project.name}</p>
                      <p className="text-xs text-gray-600 mb-2">{project.description}</p>
                      <div className="flex flex-wrap gap-1">
                        {project.tech.map((tech, i) => (
                          <span key={i} className="bg-white text-purple-700 px-2 py-0.5 rounded text-xs">
                            {tech}
                          </span>
                        ))}
                      </div>
                    </div>
                  ))}
                </div>

                {/* Skills */}
                <div className="mb-4">
                  <h3 className="text-sm font-bold text-gray-900 mb-2 flex items-center gap-2">
                    <Zap className="w-4 h-4" />
                    Skills
                  </h3>
                  <div className="flex flex-wrap gap-2">
                    {currentProfile.skills.map((skill, idx) => (
                      <span key={idx} className="bg-blue-100 text-blue-700 px-3 py-1 rounded-full text-xs font-medium">
                        {skill}
                      </span>
                    ))}
                  </div>
                </div>

                {/* Looking For */}
                <div className="mb-4">
                  <h3 className="text-sm font-bold text-gray-900 mb-2">🎯 Looking For</h3>
                  <div className="flex flex-wrap gap-2">
                    {currentProfile.lookingFor.map((role, idx) => (
                      <span key={idx} className="bg-green-100 text-green-700 px-3 py-1 rounded-full text-xs font-medium">
                        {role}
                      </span>
                    ))}
                  </div>
                </div>

                {/* Achievements */}
                <div className="mb-4">
                  <h3 className="text-sm font-bold text-gray-900 mb-2 flex items-center gap-2">
                    <Award className="w-4 h-4" />
                    Achievements
                  </h3>
                  <div className="space-y-1">
                    {currentProfile.achievements.map((achievement, idx) => (
                      <div key={idx} className="flex items-center gap-2 text-xs text-gray-700">
                        <span className="text-yellow-500">🏆</span>
                        {achievement}
                      </div>
                    ))}
                  </div>
                </div>
              </>
            )}
          </div>
        </div>
      </div>

      {/* Action Buttons */}
      <div className="flex justify-center gap-6 mb-4 px-4">
        <button
          onClick={() => handleSwipe('left')}
          className="bg-white w-16 h-16 rounded-full shadow-xl flex items-center justify-center hover:scale-110 transition-transform active:scale-95 border-2 border-gray-200"
        >
          <X className="w-7 h-7 text-red-500" />
        </button>
        
        <button
          onClick={() => handleSwipe('right')}
          className="bg-gradient-to-br from-pink-500 to-purple-600 w-20 h-20 rounded-full shadow-xl flex items-center justify-center hover:scale-110 transition-transform active:scale-95"
        >
          <Heart className="w-9 h-9 text-white" fill="white" />
        </button>
      </div>

      {/* Info */}
      <div className="text-center text-gray-600 text-sm px-4">
        <p>{currentIndex + 1} / {currentProfiles.length} profiles</p>
      </div>
    </div>
  );

  // Matches Page Component
  const MatchesPage = () => (
    <div>
      <div className="bg-gradient-to-r from-purple-600 to-blue-600 p-6 rounded-b-3xl mb-6 shadow-lg">
        <h1 className="text-3xl font-bold text-white mb-2">Your Matches</h1>
        <p className="text-purple-100 text-sm">{matches.length} connections ready to chat</p>
      </div>

      <div className="px-4 space-y-3">
        {matches.length === 0 ? (
          <div className="text-center py-12">
            <div className="text-6xl mb-4">💬</div>
            <h3 className="text-xl font-bold text-gray-900 mb-2">No matches yet</h3>
            <p className="text-gray-600 mb-4">Start swiping to find your perfect match!</p>
            <button
              onClick={() => setCurrentPage('discover')}
              className="bg-gradient-to-r from-purple-600 to-blue-600 text-white px-6 py-3 rounded-full font-semibold"
            >
              Start Discovering
            </button>
          </div>
        ) : (
          matches.map((match) => (
            <div
              key={match.id}
              onClick={() => {
                setSelectedMatch(match);
                setCurrentPage('chat');
              }}
              className="bg-white rounded-2xl p-4 shadow-md hover:shadow-lg transition-shadow cursor-pointer"
            >
              <div className="flex items-center gap-4">
                <div className={`w-16 h-16 rounded-full bg-gradient-to-br ${match.color || 'from-purple-400 to-pink-400'} flex items-center justify-center text-3xl`}>
                  {match.image}
                </div>
                <div className="flex-1">
                  <div className="flex items-center justify-between">
                    <h3 className="font-bold text-gray-900">{match.name}</h3>
                    {match.unread > 0 && (
                      <span className="bg-red-500 text-white text-xs font-bold px-2 py-1 rounded-full">
                        {match.unread}
                      </span>
                    )}
                  </div>
                  <p className="text-sm text-gray-600">{match.tagline}</p>
                  <p className="text-xs text-gray-500 mt-1">{match.lastMessage}</p>
                </div>
              </div>
            </div>
          ))
        )}
      </div>
    </div>
  );

  // Chat Page Component
  const ChatPage = () => {
    const [message, setMessage] = useState('');
    const sampleMessages = [
      { sender: 'them', text: "Hi! Thanks for matching with us!", time: "10:30 AM" },
      { sender: 'them', text: "We'd love to learn more about your experience with React and Node.js", time: "10:31 AM" },
      { sender: 'you', text: "Thanks! I'd be excited to discuss. I've been working with React for 2 years.", time: "10:45 AM" },
      { sender: 'them', text: "That's great! When would you be available for a quick call?", time: "10:47 AM" }
    ];

    return (
      <div className="flex flex-col h-screen">
        {/* Chat Header */}
        <div className="bg-gradient-to-r from-purple-600 to-blue-600 p-4 shadow-lg flex items-center gap-3">
          <button onClick={() => setCurrentPage('matches')} className="text-white">
            <ArrowLeft className="w-6 h-6" />
          </button>
          <div className={`w-12 h-12 rounded-full bg-gradient-to-br ${selectedMatch?.color || 'from-purple-400 to-pink-400'} flex items-center justify-center text-2xl`}>
            {selectedMatch?.image}
          </div>
          <div>
            <h2 className="text-white font-bold">{selectedMatch?.name}</h2>
            <p className="text-purple-100 text-xs">{selectedMatch?.tagline}</p>
          </div>
        </div>

        {/* Messages */}
        <div className="flex-1 overflow-y-auto p-4 bg-gray-50">
          {sampleMessages.map((msg, idx) => (
            <div key={idx} className={`mb-4 flex ${msg.sender === 'you' ? 'justify-end' : 'justify-start'}`}>
              <div className={`max-w-[70%] ${msg.sender === 'you' ? 'bg-purple-600 text-white' : 'bg-white text-gray-900'} rounded-2xl px-4 py-2 shadow`}>
                <p className="text-sm">{msg.text}</p>
                <p className={`text-xs mt-1 ${msg.sender === 'you' ? 'text-purple-200' : 'text-gray-500'}`}>
                  {msg.time}
                </p>
              </div>
            </div>
          ))}
        </div>

        {/* Message Input */}
        <div className="bg-white p-4 border-t flex items-center gap-2">
          <input
            type="text"
            value={message}
            onChange={(e) => setMessage(e.target.value)}
            placeholder="Type a message..."
            className="flex-1 bg-gray-100 rounded-full px-4 py-3 focus:outline-none focus:ring-2 focus:ring-purple-600"
          />
          <button className="bg-gradient-to-r from-purple-600 to-blue-600 text-white p-3 rounded-full">
            <Send className="w-5 h-5" />
          </button>
        </div>
      </div>
    );
  };

  // Profile Page Component
  const ProfilePage = () => {
    const userProfile = viewMode === 'student' ? students[0] : startups[0];
    
    return (
      <div className="pb-20">
        <div className="bg-gradient-to-r from-purple-600 to-blue-600 p-6 rounded-b-3xl mb-6 shadow-lg">
          <h1 className="text-3xl font-bold text-white mb-2">Your Profile</h1>
          <p className="text-purple-100 text-sm">Manage your information</p>
        </div>

        <div className="px-4">
          <div className="bg-white rounded-2xl p-6 shadow-md mb-4">
            <div className={`w-24 h-24 rounded-full bg-gradient-to-br ${userProfile.color} flex items-center justify-center text-5xl mx-auto mb-4`}>
              {userProfile.image}
            </div>
            <h2 className="text-2xl font-bold text-center text-gray-900">{userProfile.name}</h2>
            <p className="text-center text-purple-600 font-semibold">
              {viewMode === 'student' ? userProfile.tagline : `${userProfile.major} • ${userProfile.year}`}
            </p>
          </div>

          <div className="space-y-3">
            <button className="w-full bg-white rounded-xl p-4 shadow-md text-left flex items-center justify-between">
              <span className="font-semibold text-gray-900">Edit Profile</span>
              <span className="text-gray-400">→</span>
            </button>
            <button className="w-full bg-white rounded-xl p-4 shadow-md text-left flex items-center justify-between">
              <span className="font-semibold text-gray-900">Preferences</span>
              <span className="text-gray-400">→</span>
            </button>
            <button className="w-full bg-white rounded-xl p-4 shadow-md text-left flex items-center justify-between">
              <span className="font-semibold text-gray-900">Settings</span>
              <span className="text-gray-400">→</span>
            </button>
            <button 
              onClick={toggleViewMode}
              className="w-full bg-gradient-to-r from-purple-600 to-blue-600 text-white rounded-xl p-4 shadow-md text-center font-semibold"
            >
              Switch to {viewMode === 'student' ? 'Startup' : 'Student'} Mode
            </button>
          </div>
        </div>
      </div>
    );
  };

  return (
    <div className="min-h-screen bg-gray-100">
      {/* Match Notification */}
      {showMatch && (
        <div className="fixed inset-0 z-50 flex items-center justify-center bg-black bg-opacity-50 backdrop-blur-sm">
          <div className="bg-gradient-to-br from-pink-500 to-purple-600 rounded-3xl p-8 text-center transform scale-110 shadow-2xl">
            <div className="text-7xl mb-4 animate-bounce">🎉</div>
            <h2 className="text-4xl font-bold text-white mb-2">It's a Match!</h2>
            <p className="text-white text-lg mb-4">You can now connect with {currentProfile.name}</p>
            <button
              onClick={() => {
                setShowMatch(false);
                setCurrentPage('matches');
              }}
              className="bg-white text-purple-600 px-6 py-3 rounded-full font-bold hover:bg-opacity-90"
            >
              Send Message
            </button>
          </div>
        </div>
      )}

      {/* Main Content */}
      <div className="max-w-md mx-auto min-h-screen bg-white shadow-xl">
        {currentPage === 'discover' && <DiscoverPage />}
        {currentPage === 'matches' && <MatchesPage />}
        {currentPage === 'chat' && <ChatPage />}
        {currentPage === 'profile' && <ProfilePage />}

        {/* Bottom Navigation */}
        {currentPage !== 'chat' && (
          <div className="fixed bottom-0 left-0 right-0 bg-white border-t shadow-lg max-w-md mx-auto">
            <div className="flex justify-around items-center py-3">
              <button
                onClick={() => setCurrentPage('discover')}
                className={`flex flex-col items-center ${currentPage === 'discover' ? 'text-purple-600' : 'text-gray-400'}`}
              >
                <Zap className="w-6 h-6" />
                <span className="text-xs mt-1 font-medium">Discover</span>
              </button>
              <button
                onClick={() => setCurrentPage('matches')}
                className={`flex flex-col items-center relative ${currentPage === 'matches' ? 'text-purple-600' : 'text-gray-400'}`}
              >
                <MessageCircle className="w-6 h-6" />
                <span className="text-xs mt-1 font-medium">Matches</span>
                {matches.length > 0 && (
                  <span className="absolute -top-1 -right-2 bg-red-500 text-white text-xs font-bold w-5 h-5 rounded-full flex items-center justify-center">
                    {matches.length}
                  </span>
                )}
              </button>
              <button
                onClick={() => setCurrentPage('profile')}
                className={`flex flex-col items-center ${currentPage === 'profile' ? 'text-purple-600' : 'text-gray-400'}`}
              >
                <User className="w-6 h-6" />
                <span className="text-xs mt-1 font-medium">Profile</span>
              </button>
            </div>
          </div>
        )}
      </div>
    </div>
  );
};

export default StartupMatchApp;
