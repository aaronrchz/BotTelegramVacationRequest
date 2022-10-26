USE [GLSYS_WatchDog]
GO

/****** Object:  Table [dbo].[GLSYS_Vacaciones_tl]    Script Date: 26/10/2022 03:09:34 p. m. ******/
SET ANSI_NULLS ON
GO

SET QUOTED_IDENTIFIER ON
GO

CREATE TABLE [dbo].[GLSYS_Vacaciones_tl](
	[id_solicitud] [varchar](50) NOT NULL,
	[id_empleado] [int] NOT NULL,
	[Fecha_solicitud] [date] NOT NULL,
	[Fecha_inicio] [date] NOT NULL,
	[Fecha_fin] [date] NOT NULL,
	[Num_dias] [int] NOT NULL,
	[Motivo] [text] NOT NULL,
	[Status] [char](10) NOT NULL,
 CONSTRAINT [PK_GLSYS_Vacaciones_tl] PRIMARY KEY CLUSTERED 
(
	[id_solicitud] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]
) ON [PRIMARY] TEXTIMAGE_ON [PRIMARY]
GO

